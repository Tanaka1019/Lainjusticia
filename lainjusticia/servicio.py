"""Lógica del gestor de tareas."""

from .almacen import AlmacenJSON
from .modelos import Prioridad, Tarea

ORDEN_PRIORIDAD = {Prioridad.ALTA: 0, Prioridad.MEDIA: 1, Prioridad.BAJA: 2}


class TareaNoEncontrada(Exception):
    pass


class ServicioTareas:
    def __init__(self, almacen: AlmacenJSON):
        self.almacen = almacen

    def añadir(self, titulo: str, prioridad: Prioridad = Prioridad.MEDIA) -> Tarea:
        tareas = self.almacen.cargar()
        nuevo_id = max((t.id for t in tareas), default=0) + 1
        tarea = Tarea(id=nuevo_id, titulo=titulo, prioridad=prioridad)
        tareas.append(tarea)
        self.almacen.guardar(tareas)
        return tarea

    def listar(self, incluir_completadas: bool = True) -> list[Tarea]:
        tareas = self.almacen.cargar()
        if not incluir_completadas:
            tareas = [t for t in tareas if not t.completada]
        return sorted(tareas, key=lambda t: (t.completada, ORDEN_PRIORIDAD[t.prioridad], t.id))

    def completar(self, id_tarea: int) -> Tarea:
        tareas = self.almacen.cargar()
        tarea = self._buscar(tareas, id_tarea)
        tarea.completada = True
        self.almacen.guardar(tareas)
        return tarea

    def borrar(self, id_tarea: int) -> Tarea:
        tareas = self.almacen.cargar()
        tarea = self._buscar(tareas, id_tarea)
        tareas.remove(tarea)
        self.almacen.guardar(tareas)
        return tarea

    @staticmethod
    def _buscar(tareas: list[Tarea], id_tarea: int) -> Tarea:
        for tarea in tareas:
            if tarea.id == id_tarea:
                return tarea
        raise TareaNoEncontrada(f"No existe la tarea {id_tarea}")
