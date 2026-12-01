
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()


# ==========================
# CONEXIÓN A MYSQL
# ==========================

def obtener_conexion():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


# ==========================
# USUARIOS
# ==========================

def obtener_usuario(username):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM usuarios WHERE username = %s",
            (username,)
        )
        return cursor.fetchone()
    finally:
        cursor.close()
        conexion.close()


def crear_usuario(username, password_hash, rol):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO usuarios (username, password_hash, rol)
            VALUES (%s, %s, %s)
        """, (username, password_hash, rol))

        conexion.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        conexion.close()



# ==========================
# LISTAR ESTUDIANTES
# ==========================

def listar_estudiantes():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                e.id,
                e.nombre,
                e.apellido,
                e.correo,
                e.carrera_id,
                c.nombre AS carrera
            FROM estudiantes e
            INNER JOIN carreras c
                ON e.carrera_id = c.id
            ORDER BY e.id
        """)

        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()


# ==========================
# VERIFICAR ESTUDIANTE
# ==========================

def existe_estudiante(estudiante_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "SELECT id FROM estudiantes WHERE id = %s",
            (estudiante_id,)
        )
        return cursor.fetchone() is not None
    finally:
        cursor.close()
        conexion.close()


# ==========================
# VERIFICAR CARRERA
# ==========================

def existe_carrera(carrera_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "SELECT id FROM carreras WHERE id = %s",
            (carrera_id,)
        )
        return cursor.fetchone() is not None
    finally:
        cursor.close()
        conexion.close()


# ==========================
# VERIFICAR CORREO
# ==========================

def existe_correo(correo, excluir_id=None):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        if excluir_id is None:
            cursor.execute(
                "SELECT id FROM estudiantes WHERE correo = %s",
                (correo,)
            )
        else:
            cursor.execute(
                """
                SELECT id FROM estudiantes
                WHERE correo = %s AND id != %s
                """,
                (correo, excluir_id)
            )

        return cursor.fetchone() is not None
    finally:
        cursor.close()
        conexion.close()


# ==========================
# CREAR ESTUDIANTE
# ==========================

def crear_estudiante(nombre, apellido, correo, carrera_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO estudiantes
                (nombre, apellido, correo, carrera_id)
            VALUES (%s, %s, %s, %s)
        """, (nombre, apellido, correo, carrera_id))

        conexion.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        conexion.close()


# ==========================
# EDITAR ESTUDIANTE
# ==========================

def editar_estudiante(estudiante_id, nombre, apellido, correo, carrera_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            UPDATE estudiantes
            SET nombre = %s,
                apellido = %s,
                correo = %s,
                carrera_id = %s
            WHERE id = %s
        """, (
            nombre,
            apellido,
            correo,
            carrera_id,
            estudiante_id
        ))

        conexion.commit()
    finally:
        cursor.close()
        conexion.close()


# ==========================
# ELIMINAR ESTUDIANTE
# ==========================

def eliminar_estudiante(estudiante_id):
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "DELETE FROM estudiantes WHERE id = %s",
            (estudiante_id,)
        )

        conexion.commit()
    finally:
        cursor.close()
        conexion.close()
