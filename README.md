Apellidos: LAMPA CHOQUE
Nombres: ALEXANDRA
Paralelo: B
CI: 11067269
Fecha: 1 de diciembre  

# Práctica 3: Autenticación y autorización con JWT en Flask

API REST de estudiantes protegida con JWT y control de acceso por roles.

## Pasos de ejecución

1. Crear y activar el entorno virtual:
   python -m venv venv
   venv\Scripts\activate
2. Instalar dependencias:
   pip install -r requirements.txt
3. Importar `academico1.sql` en phpMyAdmin.
4. Crear un archivo `.env` con:
   JWT_SECRET=una_clave_larga_y_aleatoria
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=
   DB_NAME=academico1
5. Iniciar el servidor:
   python app.py

## Usuarios de prueba

| username | password  | rol    |
|----------|-----------|--------|
| admin    | admin123  | admin  |
| editor   | editor123 | editor |

## Endpoints

| Ruta                  | Método | Acceso        |
|-----------------------|--------|---------------|
| /api/login            | POST   | Público       |
| /api/estudiantes      | GET    | Público       |
| /api/estudiantes      | POST   | editor, admin |
| /api/estudiantes/<id> | PUT    | editor, admin |
| /api/estudiantes/<id> | DELETE | admin         |

## Capturas

Las pruebas con Thunder Client están en la carpeta `capturas/`.