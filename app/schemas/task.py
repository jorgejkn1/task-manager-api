from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.task import PrioridadEnum, EstadoEnum

class TaskCreate(BaseModel):
    titulo: str
    descripcion: Optional[str] = None
    prioridad: PrioridadEnum = PrioridadEnum.media

class TaskUpdate(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    prioridad: Optional[PrioridadEnum] = None
    estado: Optional[EstadoEnum] = None
    completada: Optional[bool] = None

class TaskResponse(BaseModel):
    id: int
    titulo: str
    descripcion: Optional[str]
    prioridad: PrioridadEnum
    estado: EstadoEnum
    completada: bool
    creado_en: datetime
    usuario_id: int

    class Config:
        from_attributes = True