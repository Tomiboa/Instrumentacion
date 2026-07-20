import unittest

from database.database import Database
from repositories.quirofano_repository import QuirofanoRepository
from models.quirofano import Quirofano


class TestQuirofanoRepository(unittest.TestCase):

    def setUp(self):

        self.db = Database(":memory:")

        self.repo = QuirofanoRepository(self.db)

    def tearDown(self):

        self.db.close()

    def test_crear_quirofano(self):

        quirofano = Quirofano(
            nombre="Quirófano 1",
            estado="Disponible"
        )

        quirofano = self.repo.create(quirofano)

        self.assertIsNotNone(quirofano.id)

    def test_buscar_quirofano(self):

        quirofano = Quirofano(
            nombre="Quirófano 1",
            estado="Disponible"
        )

        quirofano = self.repo.create(quirofano)

        encontrado = self.repo.get_by_id(quirofano.id)

        self.assertEqual(
            encontrado.nombre,
            "Quirófano 1"
        )

    def test_actualizar_quirofano(self):

        quirofano = Quirofano(
            nombre="Quirófano 1",
            estado="Disponible"
        )

        quirofano = self.repo.create(quirofano)

        quirofano.estado = "Ocupado"

        self.repo.update(quirofano)

        actualizado = self.repo.get_by_id(quirofano.id)

        self.assertEqual(
            actualizado.estado,
            "Ocupado"
        )

    def test_eliminar_quirofano(self):

        quirofano = Quirofano(
            nombre="Quirófano 1",
            estado="Disponible"
        )

        quirofano = self.repo.create(quirofano)

        self.repo.delete(quirofano.id)

        eliminado = self.repo.get_by_id(quirofano.id)

        self.assertIsNone(eliminado)


if __name__ == "__main__":
    unittest.main()