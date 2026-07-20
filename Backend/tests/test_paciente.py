import unittest

from database.database import Database
from repositories.paciente_repository import PacienteRepository
from models.paciente import Paciente


class TestPacienteRepository(unittest.TestCase):

    def setUp(self):

        self.db = Database(":memory:")

        self.repo = PacienteRepository(self.db)


    def test_crear_paciente(self):

        paciente = Paciente(
            dni="40123456",
            nombre="Tomás",
            apellido="Gómez",
            fecha_nacimiento="2001-03-10",
            sexo="M",
            grupo_sanguineo="O",
            factor_rh="+",
            alergias="",
            obra_social="OSDE",
            observaciones=""
        )

        paciente = self.repo.create(paciente)

        self.assertIsNotNone(paciente.id)


    def test_buscar_paciente(self):

        paciente = Paciente(
            dni="40123456",
            nombre="Tomás",
            apellido="Gómez",
            fecha_nacimiento="2001-03-10",
            sexo="M",
            grupo_sanguineo="O",
            factor_rh="+",
            alergias="",
            obra_social="OSDE",
            observaciones=""
        )

        paciente = self.repo.create(paciente)

        encontrado = self.repo.get_by_id(paciente.id)

        self.assertEqual(encontrado.nombre, "Tomás")


    def test_actualizar_paciente(self):

        paciente = Paciente(
            dni="40123456",
            nombre="Tomás",
            apellido="Gómez",
            fecha_nacimiento="2001-03-10",
            sexo="M",
            grupo_sanguineo="O",
            factor_rh="+",
            alergias="",
            obra_social="OSDE",
            observaciones=""
        )

        paciente = self.repo.create(paciente)

        paciente.obra_social = "Swiss Medical"

        self.repo.update(paciente)

        actualizado = self.repo.get_by_id(paciente.id)

        self.assertEqual(
            actualizado.obra_social,
            "Swiss Medical"
        )


    def test_eliminar_paciente(self):

        paciente = Paciente(
            dni="40123456",
            nombre="Tomás",
            apellido="Gómez",
            fecha_nacimiento="2001-03-10",
            sexo="M",
            grupo_sanguineo="O",
            factor_rh="+",
            alergias="",
            obra_social="OSDE",
            observaciones=""
        )

        paciente = self.repo.create(paciente)

        self.repo.delete(paciente.id)

        eliminado = self.repo.get_by_id(paciente.id)

        self.assertIsNone(eliminado)

    def tearDown(self):
        self.db.close()

if __name__ == "__main__":
    unittest.main()