import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

# Base de datos en memoria solo para tests
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

# Reemplaza la BD real con la de tests
app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

client = TestClient(app)

# ==================== TESTS DE AUTENTICACIÓN ====================

def test_register_user():
    """Un usuario nuevo puede registrarse"""
    response = client.post("/auth/register", json={
        "nombre": "Test User",
        "email": "test@test.com",
        "password": "123456"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@test.com"
    assert data["nombre"] == "Test User"

def test_register_duplicate_email():
    """No se puede registrar dos veces el mismo email"""
    client.post("/auth/register", json={
        "nombre": "Test User",
        "email": "test@test.com",
        "password": "123456"
    })
    response = client.post("/auth/register", json={
        "nombre": "Otro User",
        "email": "test@test.com",
        "password": "654321"
    })
    assert response.status_code == 400

def test_login_success():
    """Un usuario registrado puede hacer login"""
    client.post("/auth/register", json={
        "nombre": "Test User",
        "email": "test@test.com",
        "password": "123456"
    })
    response = client.post("/auth/login", data={
        "username": "test@test.com",
        "password": "123456"
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_password():
    """Login con contraseña incorrecta devuelve 401"""
    client.post("/auth/register", json={
        "nombre": "Test User",
        "email": "test@test.com",
        "password": "123456"
    })
    response = client.post("/auth/login", data={
        "username": "test@test.com",
        "password": "wrongpassword"
    })
    assert response.status_code == 401

# ==================== TESTS DE TAREAS ====================

def get_auth_token():
    """Helper: registra un usuario y devuelve su token"""
    client.post("/auth/register", json={
        "nombre": "Test User",
        "email": "test@test.com",
        "password": "123456"
    })
    response = client.post("/auth/login", data={
        "username": "test@test.com",
        "password": "123456"
    })
    return response.json()["access_token"]

def test_create_task():
    """Usuario autenticado puede crear una tarea"""
    token = get_auth_token()
    response = client.post("/tasks/",
        json={
            "titulo": "Tarea de prueba",
            "descripcion": "Descripcion de prueba",
            "prioridad": "alta"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["titulo"] == "Tarea de prueba"
    assert data["prioridad"] == "alta"
    assert data["estado"] == "pendiente"

def test_get_tasks():
    """Usuario puede obtener su lista de tareas"""
    token = get_auth_token()
    client.post("/tasks/",
        json={"titulo": "Tarea 1", "prioridad": "media"},
        headers={"Authorization": f"Bearer {token}"}
    )
    response = client.get("/tasks/",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["titulo"] == "Tarea 1"

def test_update_task():
    """Usuario puede actualizar una tarea"""
    token = get_auth_token()
    create = client.post("/tasks/",
        json={"titulo": "Tarea original", "prioridad": "baja"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = create.json()["id"]
    response = client.put(f"/tasks/{task_id}",
        json={"titulo": "Tarea actualizada", "estado": "completada"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["titulo"] == "Tarea actualizada"
    assert response.json()["estado"] == "completada"

def test_delete_task():
    """Usuario puede eliminar una tarea"""
    token = get_auth_token()
    create = client.post("/tasks/",
        json={"titulo": "Tarea a eliminar", "prioridad": "baja"},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = create.json()["id"]
    response = client.delete(f"/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 204

def test_create_task_without_auth():
    """Sin token no se puede crear tareas"""
    response = client.post("/tasks/",
        json={"titulo": "Tarea sin auth", "prioridad": "alta"}
    )
    assert response.status_code == 401