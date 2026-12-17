"""Persistencia de tareas en un archivo JSON."""

import json
from pathlib import Path

from .modelos import Tarea


class AlmacenJSON:
    def __init__(self, ruta: str | Path = "tareas.json"):
        self.ruta = Path(ruta)

    def cargar(self) -> list[Tarea]:
        if not self.ruta.exists():
            return []
        with self.ruta.open(encoding="utf-8") as f:
            return [Tarea.desde_dict(d) for d in json.load(f)]

    def guardar(self, tareas: list[Tarea]) -> None:
        with self.ruta.open("w", encoding="utf-8") as f:
            json.dump([t.a_dict() for t in tareas], f, ensure_ascii=False, indent=2)
