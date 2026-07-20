from models.paciente import Paciente
from repositories.repository_base import RepositoryBase


class PacienteRepository(RepositoryBase):

    def create(self, paciente: Paciente) -> Paciente:

        query = """
        INSERT INTO pacientes (
            dni,
            nombre,
            apellido,
            fecha_nacimiento,
            sexo,
            grupo_sanguineo,
            factor_rh,
            alergias,
            obra_social,
            observaciones
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        cursor = self.execute(
            query,
            (
                paciente.dni,
                paciente.nombre,
                paciente.apellido,
                paciente.fecha_nacimiento,
                paciente.sexo,
                paciente.grupo_sanguineo,
                paciente.factor_rh,
                paciente.alergias,
                paciente.obra_social,
                paciente.observaciones,
            ),
        )

        paciente.id = cursor.lastrowid

        return paciente

    def get_all(self) -> list[Paciente]:

        query = "SELECT * FROM pacientes"

        rows = self.fetch_all(query)

        return [Paciente.from_db(row) for row in rows]

    def get_by_id(self, paciente_id: int) -> Paciente | None:

        query = "SELECT * FROM pacientes WHERE id = ?"

        row = self.fetch_one(query, (paciente_id,))

        if row is None:
            return None

        return Paciente.from_db(row)

    def update(self, paciente: Paciente) -> None:

        query = """
        UPDATE pacientes
        SET
            dni = ?,
            nombre = ?,
            apellido = ?,
            fecha_nacimiento = ?,
            sexo = ?,
            grupo_sanguineo = ?,
            factor_rh = ?,
            alergias = ?,
            obra_social = ?,
            observaciones = ?
        WHERE id = ?
        """

        self.execute(
            query,
            (
                paciente.dni,
                paciente.nombre,
                paciente.apellido,
                paciente.fecha_nacimiento,
                paciente.sexo,
                paciente.grupo_sanguineo,
                paciente.factor_rh,
                paciente.alergias,
                paciente.obra_social,
                paciente.observaciones,
                paciente.id,
            ),
        )

    def delete(self, paciente_id: int) -> None:

        query = "DELETE FROM pacientes WHERE id = ?"

        self.execute(query, (paciente_id,))