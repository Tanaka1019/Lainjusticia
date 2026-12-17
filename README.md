# Lainjusticia

Gestor de tareas sencillo por línea de comandos, escrito en Python (sin dependencias externas).

## Uso

```bash
python -m lainjusticia añadir "Estudiar climatización" --prioridad alta
python -m lainjusticia listar
python -m lainjusticia completar 1
python -m lainjusticia borrar 1
```

Las tareas se guardan en `tareas.json` en la carpeta actual.

## Estructura

| Archivo | Qué hace |
|---|---|
| `lainjusticia/__main__.py` | Punto de entrada para `python -m lainjusticia` |
| `lainjusticia/cli.py` | Interpreta los comandos y muestra resultados |
| `lainjusticia/servicio.py` | Lógica: añadir, listar, completar y borrar tareas |
| `lainjusticia/almacen.py` | Lee y guarda las tareas en JSON |
| `lainjusticia/modelos.py` | Clase `Tarea` y prioridades |
| `tests/test_servicio.py` | Pruebas de la lógica |

Flujo: `__main__` → `cli` → `servicio` → `almacen` → `modelos`.

## Pruebas

```bash
python -m unittest discover tests
```
