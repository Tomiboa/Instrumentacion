from models.cirugia import Cirugia
from repositories.repository_base import RepositoryBase


class CirugiaRepository(RepositoryBase):

    def create(self, cirugia):

        query = """
        INSERT INTO cirugias(
            paciente_id,
            tipo_cirugia_id,
            quirofano_id,
            fecha_programada,
            fecha_inicio,
            fecha_fin,
            estado,
            prioridad,
            creado_por,
            observaciones
        )
        VALUES(?,?,?,?,?,?,?,?,?,?)
        """

        cursor = self.execute(
            query,
            (
                cirugia.paciente_id,
                cirugia.tipo_cirugia_id,
                cirugia.quirofano_id,
                cirugia.fecha_programada,
                cirugia.fecha_inicio,
                cirugia.fecha_fin,
                cirugia.estado,
                cirugia.prioridad,
                cirugia.creado_por,
                cirugia.observaciones
            )
        )

        cirugia.id = cursor.lastrowid

        return cirugia

    def get_all(self):

        query = "SELECT * FROM cirugias"

        rows = self.fetch_all(query)

        return [Cirugia.from_db(row) for row in rows]

    def get_by_id(self, id):

        query = "SELECT * FROM cirugias WHERE id=?"

        row = self.fetch_one(query, (id,))

        return Cirugia.from_db(row)

    def update(self, cirugia):

        query = """
        UPDATE cirugias
        SET
            paciente_id=?,
            tipo_cirugia_id=?,
            quirofano_id=?,
            fecha_programada=?,
            fecha_inicio=?,
            fecha_fin=?,
            estado=?,
            prioridad=?,
            creado_por=?,
            observaciones=?
        WHERE id=?
        """

        self.execute(
            query,
            (
                cirugia.paciente_id,
                cirugia.tipo_cirugia_id,
                cirugia.quirofano_id,
                cirugia.fecha_programada,
                cirugia.fecha_inicio,
                cirugia.fecha_fin,
                cirugia.estado,
                cirugia.prioridad,
                cirugia.creado_por,
                cirugia.observaciones,
                cirugia.id
            )
        )

        return cirugia

    def delete(self, id):

        query = "DELETE FROM cirugias WHERE id=?"

        self.execute(query, (id,))