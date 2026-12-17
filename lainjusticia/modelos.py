"""Modelos de datos del gestor de tareas."""

from dataclasses import dataclass, asdict
from enum import Enum


class Prioridad(str, Enum):
    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


@dataclass
class Tarea:
    id: int
    titulo: str
    prioridad: Prioridad = Prioridad.MEDIA
    completada: bool = False

    def a_dict(self) -> dict:
        datos = asdict(self)
        datos["prioridad"] = self.prioridad.value
        return datos

    @classmethod
    def desde_dict(cls, datos: dict) -> "Tarea":
        return cls(
            id=datos["id"],
            titulo=datos["titulo"],
            prioridad=Prioridad(datos.get("prioridad", "media")),
            completada=datos.get("completada", False),
        )
