from models.personal import Personal
from repositories.repository_base import RepositoryBase


class PersonalRepository(RepositoryBase):

    def create(self, personal):

        query = """
        INSERT INTO personal(
            nombre,
            apellido,
            matricula,
            profesion
        )
        VALUES(?,?,?,?)
        """

        cursor = self.execute(
            query,
            (
                personal.nombre,
                personal.apellido,
                personal.matricula,
                personal.profesion
            )
        )

        personal.id = cursor.lastrowid

        return personal

    def get_all(self):

        query = "SELECT * FROM personal"

        rows = self.fetch_all(query)

        return [Personal.from_db(row) for row in rows]

    def get_by_id(self, id):

        query = "SELECT * FROM personal WHERE id=?"

        row = self.fetch_one(query, (id,))

        return Personal.from_db(row)

    def update(self, personal):

        query = """
        UPDATE personal
        SET
            nombre=?,
            apellido=?,
            matricula=?,
            profesion=?
        WHERE id=?
        """

        self.execute(
            query,
            (
                personal.nombre,
                personal.apellido,
                personal.matricula,
                personal.profesion,
                personal.id
            )
        )

        return personal

    def delete(self, id):

        query = "DELETE FROM personal WHERE id=?"

        self.execute(query, (id,))