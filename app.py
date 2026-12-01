
from datetime import timedelta
import os
import re

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import check_password_hash

import db
from auth import rol_requerido

load_dotenv()

app = Flask(__name__)

app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)

jwt = JWTManager(app)


# ==========================
# VALIDACIONES
# ==========================

def correo_valido(correo):
    patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.fullmatch(patron, correo) is not None


def validar_datos(datos):
    if not isinstance(datos, dict):
        return None, (
            jsonify({"mensaje": "Debe enviar un objeto JSON"}),
            400
        )

    nombre = datos.get("nombre")
    apellido = datos.get("apellido")
    correo = datos.get("correo")
    carrera_id = datos.get("carrera_id")

    if not all([
        isinstance(nombre, str) and nombre.strip(),
        isinstance(apellido, str) and apellido.strip(),
        isinstance(correo, str) and correo.strip(),
        carrera_id is not None
        and not isinstance(carrera_id, bool)
    ]):
        return None, (
            jsonify({"mensaje": "Todos los campos son obligatorios"}),
            400
        )

    try:
        carrera_id = int(carrera_id)
        if carrera_id <= 0:
            raise ValueError
    except (ValueError, TypeError):
        return None, (
            jsonify({"mensaje": "La carrera debe tener un ID válido"}),
            400
        )

    nombre = nombre.strip()
    apellido = apellido.strip()
    correo = correo.strip()

    if not correo_valido(correo):
        return None, (
            jsonify({"mensaje": "Correo inválido"}),
            400
        )

    return {
        "nombre": nombre,
        "apellido": apellido,
        "correo": correo,
        "carrera_id": carrera_id
    }, None


# ==========================
# LOGIN
# ==========================

@app.route("/api/login", methods=["POST"])
def login():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "mensaje": "Debe enviar un objeto JSON"
        }), 400

    username = datos.get("username")
    password = datos.get("password")

    if not username or not password:
        return jsonify({
            "mensaje": "Usuario y contraseña son obligatorios"
        }), 400

    usuario = db.obtener_usuario(username)

    if usuario is None:
        return jsonify({
            "mensaje": "Usuario o contraseña incorrectos"
        }), 401

    if not check_password_hash(
        usuario["password_hash"], password
    ):
        return jsonify({
            "mensaje": "Usuario o contraseña incorrectos"
        }), 401

    token = create_access_token(
        identity=usuario["username"],
        additional_claims={
            "rol": usuario["rol"]
        }
    )

    return jsonify({
        "access_token": token
    }), 200


# ==========================
# LISTAR ESTUDIANTES - GET
# PÚBLICO
# ==========================

@app.route("/api/estudiantes", methods=["GET"])
def obtener_estudiantes():

    estudiantes = db.listar_estudiantes()

    return jsonify(estudiantes), 200


# ==========================
# CREAR ESTUDIANTE - POST
# ADMIN Y EDITOR
# ==========================

@app.route("/api/estudiantes", methods=["POST"])
@rol_requerido("admin", "editor")
def registrar_estudiante():

    datos = request.get_json(silent=True)

    estudiante, error = validar_datos(datos)

    if error:
        return error

    if db.existe_correo(estudiante["correo"]):
        return jsonify({
            "mensaje": "El correo ya existe"
        }), 409

    if not db.existe_carrera(estudiante["carrera_id"]):
        return jsonify({
            "mensaje": "La carrera no existe"
        }), 400

    nuevo_id = db.crear_estudiante(
        estudiante["nombre"],
        estudiante["apellido"],
        estudiante["correo"],
        estudiante["carrera_id"]
    )

    return jsonify({
        "mensaje": "Estudiante registrado correctamente",
        "id": nuevo_id
    }), 201


# ==========================
# EDITAR ESTUDIANTE - PUT
# ADMIN Y EDITOR
# ==========================

@app.route("/api/estudiantes/<int:id>", methods=["PUT"])
@rol_requerido("admin", "editor")
def actualizar_estudiante(id):

    if not db.existe_estudiante(id):
        return jsonify({
            "mensaje": "Estudiante no encontrado"
        }), 404

    datos = request.get_json(silent=True)

    estudiante, error = validar_datos(datos)

    if error:
        return error

    if db.existe_correo(estudiante["correo"], excluir_id=id):
        return jsonify({
            "mensaje": "El correo ya existe"
        }), 409

    if not db.existe_carrera(estudiante["carrera_id"]):
        return jsonify({
            "mensaje": "La carrera no existe"
        }), 400

    db.editar_estudiante(
        id,
        estudiante["nombre"],
        estudiante["apellido"],
        estudiante["correo"],
        estudiante["carrera_id"]
    )

    return jsonify({
        "mensaje": "Estudiante actualizado correctamente"
    }), 200


# ==========================
# ELIMINAR ESTUDIANTE - DELETE
# SOLO ADMIN
# ==========================

@app.route("/api/estudiantes/<int:id>", methods=["DELETE"])
@rol_requerido("admin")
def borrar_estudiante(id):

    if not db.existe_estudiante(id):
        return jsonify({
            "mensaje": "Estudiante no encontrado"
        }), 404

    db.eliminar_estudiante(id)

    return jsonify({
        "mensaje": "Estudiante eliminado correctamente"
    }), 200


# ==========================
# INICIAR SERVIDOR
# ==========================

if __name__ == "__main__":
    app.run(debug=True)
