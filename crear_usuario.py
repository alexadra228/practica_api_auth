
from werkzeug.security import generate_password_hash
import db


def registrar(username, password, rol):

    password_hash = generate_password_hash(password)

    db.crear_usuario(
        username,
        password_hash,
        rol
    )

    print(f"Usuario {username} creado correctamente.")


if __name__ == "__main__":
    registrar("admin", "admin123", "admin")
    registrar("editor", "editor123", "editor")
