# Task Manager API

API REST construida con **FastAPI** para gestionar tareas asociadas a usuarios. El proyecto esta pensado para usar **PostgreSQL**, **SQLAlchemy** como ORM y autenticacion con **JWT**.

> Estado actual: la base del proyecto ya define la aplicacion FastAPI, los modelos principales de base de datos y los endpoints iniciales. Algunos modulos como `database.py`, `schemas`, `security.py` y las rutas CRUD aun estan pendientes de implementacion.

## Caracteristicas principales

- API REST con FastAPI.
- Modelos SQLAlchemy para usuarios y tareas.
- Relacion uno a muchos entre usuarios y tareas.
- Configuracion preparada para PostgreSQL mediante variables de entorno.
- Dependencias incluidas para autenticacion JWT y hashing de contrasenas.
- Documentacion interactiva disponible con Swagger UI y ReDoc.

## Tecnologias utilizadas

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- PostgreSQL
- Psycopg2
- Pydantic
- Python Dotenv
- Python JOSE
- Passlib / Bcrypt
- Pytest

## Estructura del proyecto

```text
task-manager-api/
|-- app/
|   |-- core/
|   |   |-- config.py        # Configuracion general del proyecto
|   |   `-- security.py      # Utilidades de seguridad y JWT
|   |-- models/
|   |   |-- task.py          # Modelo de tareas
|   |   `-- user.py          # Modelo de usuarios
|   |-- schemas/
|   |   |-- task.py          # Esquemas Pydantic para tareas
|   |   `-- user.py          # Esquemas Pydantic para usuarios
|   |-- database.py          # Conexion a la base de datos
|   `-- main.py              # Punto de entrada de la API
|-- tests/
|   `-- test_tasks.py        # Pruebas automatizadas
|-- .env                     # Variables de entorno locales
|-- .gitignore
|-- requirements.txt
`-- README.md
```

## Modelos de datos

### Usuario

El modelo `User` representa a los usuarios del sistema.

Campos principales:

- `id`: identificador unico.
- `nombre`: nombre del usuario.
- `email`: correo unico del usuario.
- `password`: contrasena almacenada de forma segura.
- `activo`: indica si el usuario esta activo.
- `creado_en`: fecha de creacion.

### Tarea

El modelo `Task` representa una tarea perteneciente a un usuario.

Campos principales:

- `id`: identificador unico.
- `titulo`: titulo de la tarea.
- `descripcion`: detalle opcional de la tarea.
- `prioridad`: `baja`, `media` o `alta`.
- `estado`: `pendiente`, `en_progreso` o `completada`.
- `completada`: indicador booleano de finalizacion.
- `creado_en`: fecha de creacion.
- `actualizado_en`: fecha de ultima actualizacion.
- `usuario_id`: usuario propietario de la tarea.

## Endpoints disponibles

Actualmente la aplicacion define estos endpoints base:

| Metodo | Ruta | Descripcion |
| ------ | ---- | ----------- |
| GET | `/` | Mensaje de bienvenida de la API |
| GET | `/health` | Verificacion simple del estado del servicio |

Cuando el servidor este ejecutandose, tambien puedes revisar la documentacion automatica en:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Requisitos previos

Antes de ejecutar el proyecto necesitas tener instalado:

- Python 3.10 o superior.
- PostgreSQL.
- Git, opcional pero recomendado.

## Configuracion local

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd task-manager-api
```

Si ya tienes el proyecto en tu maquina, solo entra a la carpeta:

```bash
cd task-manager-api
```

### 2. Crear y activar un entorno virtual

En Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

En macOS o Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crea un archivo `.env` en la raiz del proyecto con esta estructura:

```env
DATABASE_URL=postgresql://usuario:password@localhost:5432/task_manager_db
SECRET_KEY=tu_clave_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Ejemplo de `DATABASE_URL`:

```env
DATABASE_URL=postgresql://postgres:admin@localhost:5432/task_manager_db
```

### 5. Crear la base de datos

Desde PostgreSQL, crea una base de datos para el proyecto:

```sql
CREATE DATABASE task_manager_db;
```

## Ejecutar el proyecto

Con el entorno virtual activado, ejecuta:

```bash
uvicorn app.main:app --reload
```

La API quedara disponible en:

```text
http://127.0.0.1:8000
```

Puedes probar el endpoint de salud en:

```text
http://127.0.0.1:8000/health
```

## Ejecutar pruebas

Para correr las pruebas automatizadas:

```bash
pytest
```

## Notas importantes de desarrollo

- `app/main.py` intenta crear las tablas automaticamente con `Base.metadata.create_all(bind=engine)`.
- Para que la aplicacion arranque correctamente, `app/database.py` debe definir al menos `engine`, `Base` y, normalmente, una sesion de base de datos.
- Los schemas Pydantic y las rutas CRUD todavia deben completarse para exponer operaciones de usuarios, autenticacion y tareas.
- El archivo `.env` no debe subirse al repositorio porque contiene configuracion sensible.

## Proximos pasos sugeridos

- Implementar la conexion en `app/database.py`.
- Crear schemas Pydantic para usuarios y tareas.
- Agregar rutas para registro, login y CRUD de tareas.
- Implementar autenticacion JWT en `app/core/security.py`.
- Completar pruebas automatizadas para endpoints y modelos.
