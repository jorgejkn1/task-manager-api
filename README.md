#  Task Manager API

API REST para gestión de tareas con autenticación JWT, desarrollada con **FastAPI** y **PostgreSQL**.

##  Tecnologías utilizadas

- **Python 3.11**
- **FastAPI** — Framework web moderno y de alto rendimiento
- **PostgreSQL** — Base de datos relacional
- **SQLAlchemy** — ORM para manejo de base de datos
- **JWT (JSON Web Tokens)** — Autenticación segura
- **Pytest** — Tests automatizados
- **Git** — Control de versiones con flujo de ramas

## Funcionalidades

- ✅ Registro e inicio de sesión de usuarios
- ✅ Autenticación con tokens JWT
- ✅ CRUD completo de tareas (crear, leer, actualizar, eliminar)
- ✅ Filtros por estado y prioridad
- ✅ Documentación automática con Swagger UI
- ✅ Tests automatizados con pytest
- ✅ Contraseñas encriptadas con bcrypt

##  Estructura del proyecto

task-manager-api/
├── app/
│   ├── core/
│   │   └── security.py       # JWT y encriptación
│   ├── models/
│   │   ├── user.py           # Modelo de usuario
│   │   └── task.py           # Modelo de tarea
│   ├── routers/
│   │   ├── auth.py           # Endpoints de autenticación
│   │   └── tasks.py          # Endpoints de tareas
│   ├── schemas/
│   │   ├── user.py           # Validación de datos de usuario
│   │   └── task.py           # Validación de datos de tarea
│   ├── database.py           # Configuración de base de datos
│   └── main.py               # Punto de entrada
├── tests/
│   └── test_tasks.py         # Tests automatizados
├── .env.example              # Variables de entorno de ejemplo
├── requirements.txt          # Dependencias del proyecto
└── README.md

## ⚙️ Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/task-manager-api.git
cd task-manager-api
```

### 2. Crear entorno virtual

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crea un archivo `.env` basado en `.env.example`:

```env
DATABASE_URL=postgresql://postgres:TU_PASSWORD@localhost:5432/taskmanager
SECRET_KEY=tu_clave_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Crear la base de datos

```sql
CREATE DATABASE taskmanager;
```

### 6. Ejecutar la aplicación

```bash
uvicorn app.main:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`

##  Documentación

Una vez ejecutada la aplicación, accede a la documentación interactiva:

- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

##  Endpoints principales

### Autenticación
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/auth/register` | Registrar nuevo usuario |
| POST | `/auth/login` | Iniciar sesión y obtener token |

### Tareas
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/tasks/` | Crear nueva tarea |
| GET | `/tasks/` | Listar tareas (con filtros) |
| GET | `/tasks/{id}` | Obtener tarea por ID |
| PUT | `/tasks/{id}` | Actualizar tarea |
| DELETE | `/tasks/{id}` | Eliminar tarea |

##  Tests

```bash
pytest tests/ -v
```

##  Flujo de trabajo Git

Este proyecto sigue el flujo de ramas por funcionalidad:


master
├── feature/setup-database
├── feature/models
├── feature/endpoints
└── feature/tests

## 👤 Autor

**Jorge Valenzuela Urbina**  
[LinkedIn](https://www.linkedin.com/in/jorge-valenzuela-1b4bb93b8/) · [GitHub](https://github.com/jorgejkn1)