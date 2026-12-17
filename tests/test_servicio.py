import tempfile
import unittest
from pathlib import Path

from lainjusticia.almacen import AlmacenJSON
from lainjusticia.modelos import Prioridad
from lainjusticia.servicio import ServicioTareas, TareaNoEncontrada


class TestServicioTareas(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        ruta = Path(self.carpeta.name) / "tareas.json"
        self.servicio = ServicioTareas(AlmacenJSON(ruta))

    def tearDown(self):
        self.carpeta.cleanup()

    def test_añadir_asigna_ids_consecutivos(self):
        a = self.servicio.añadir("Primera")
        b = self.servicio.añadir("Segunda")
        self.assertEqual((a.id, b.id), (1, 2))

    def test_listar_ordena_por_prioridad(self):
        self.servicio.añadir("Baja", Prioridad.BAJA)
        self.servicio.añadir("Alta", Prioridad.ALTA)
        titulos = [t.titulo for t in self.servicio.listar()]
        self.assertEqual(titulos, ["Alta", "Baja"])

    def test_completar_y_filtrar_pendientes(self):
        tarea = self.servicio.añadir("Hacer")
        self.servicio.completar(tarea.id)
        self.assertEqual(self.servicio.listar(incluir_completadas=False), [])

    def test_borrar_inexistente_lanza_error(self):
        with self.assertRaises(TareaNoEncontrada):
            self.servicio.borrar(99)


if __name__ == "__main__":
    unittest.main()
