from fastapi import FastAPI
from app.database import engine, Base
from app import models

# Crea todas las tablas en PostgreSQL automáticamente
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="API REST para gestión de tareas con autenticación JWT",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"mensaje": "Bienvenido a Task Manager API "}

@app.get("/health")
def health_check():
    return {"status": "ok"}