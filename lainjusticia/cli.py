"""Interfaz de línea de comandos."""

import argparse
import sys

from .almacen import AlmacenJSON
from .modelos import Prioridad, Tarea
from .servicio import ServicioTareas, TareaNoEncontrada


def formatear(tarea: Tarea) -> str:
    marca = "x" if tarea.completada else " "
    return f"[{marca}] {tarea.id:>3}  ({tarea.prioridad.value:<5})  {tarea.titulo}"


def crear_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="lainjusticia", description="Gestor de tareas")
    parser.add_argument("--archivo", default="tareas.json", help="Archivo JSON de tareas")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_añadir = sub.add_parser("añadir", help="Añade una tarea")
    p_añadir.add_argument("titulo")
    p_añadir.add_argument("--prioridad", choices=[p.value for p in Prioridad], default="media")

    p_listar = sub.add_parser("listar", help="Lista las tareas")
    p_listar.add_argument("--pendientes", action="store_true", help="Oculta las completadas")

    for nombre in ("completar", "borrar"):
        p = sub.add_parser(nombre, help=f"{nombre.capitalize()} una tarea")
        p.add_argument("id", type=int)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = crear_parser().parse_args(argv)
    servicio = ServicioTareas(AlmacenJSON(args.archivo))

    try:
        if args.comando == "añadir":
            tarea = servicio.añadir(args.titulo, Prioridad(args.prioridad))
            print(f"Añadida: {formatear(tarea)}")
        elif args.comando == "listar":
            tareas = servicio.listar(incluir_completadas=not args.pendientes)
            print("\n".join(formatear(t) for t in tareas) or "No hay tareas.")
        elif args.comando == "completar":
            print(f"Completada: {formatear(servicio.completar(args.id))}")
        elif args.comando == "borrar":
            print(f"Borrada: {formatear(servicio.borrar(args.id))}")
    except TareaNoEncontrada as error:
        print(error, file=sys.stderr)
        return 1
    return 0
