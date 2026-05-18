from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class PrioridadEnum(str, enum.Enum):
    baja = "baja"
    media = "media"
    alta = "alta"

class EstadoEnum(str, enum.Enum):
    pendiente = "pendiente"
    en_progreso = "en_progreso"
    completada = "completada"

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False)
    descripcion = Column(String(500), nullable=True)
    prioridad = Column(Enum(PrioridadEnum), default=PrioridadEnum.media)
    estado = Column(Enum(EstadoEnum), default=EstadoEnum.pendiente)
    completada = Column(Boolean, default=False)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())
    actualizado_en = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relación con el usuario (llave foránea)
    usuario_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    usuario = relationship("User", backref="tasks")