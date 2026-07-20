from models.quirofano import Quirofano
from repositories.repository_base import RepositoryBase


class QuirofanoRepository(RepositoryBase):

    def create(self, quirofano: Quirofano) -> Quirofano:

        query = """
        INSERT INTO quirofanos(
            nombre,
            estado
        )
        VALUES(?,?)
        """

        cursor = self.execute(
            query,
            (
                quirofano.nombre,
                quirofano.estado
            )
        )

        quirofano.id = cursor.lastrowid

        return quirofano

    def get_all(self):

        query = "SELECT * FROM quirofanos"

        rows = self.fetch_all(query)

        return [Quirofano.from_db(row) for row in rows]

    def get_by_id(self, id):

        query = "SELECT * FROM quirofanos WHERE id=?"

        row = self.fetch_one(query, (id,))

        return Quirofano.from_db(row)

    def update(self, quirofano: Quirofano):

        query = """
        UPDATE quirofanos
        SET
            nombre=?,
            estado=?
        WHERE id=?
        """

        self.execute(
            query,
            (
                quirofano.nombre,
                quirofano.estado,
                quirofano.id
            )
        )

    def delete(self, id):

        query = "DELETE FROM quirofanos WHERE id=?"

        self.execute(query, (id,))