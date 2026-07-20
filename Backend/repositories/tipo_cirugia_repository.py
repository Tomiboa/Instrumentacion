from models.tipo_cirugia import TipoCirugia
from repositories.repository_base import RepositoryBase


class TipoCirugiaRepository(RepositoryBase):

    def create(self, tipo: TipoCirugia):

        query = """
        INSERT INTO tipos_cirugia(
            nombre,
            descripcion,
            tiempo_estimado,
            requiere_sangre,
            unidades_recomendadas
        )
        VALUES(?,?,?,?,?)
        """

        cursor = self.execute(
            query,
            (
                tipo.nombre,
                tipo.descripcion,
                tipo.tiempo_estimado,
                int(tipo.requiere_sangre),
                tipo.unidades_recomendadas
            )
        )

        tipo.id = cursor.lastrowid

        return tipo

    def get_all(self):

        rows = self.fetch_all(
            "SELECT * FROM tipos_cirugia"
        )

        return [TipoCirugia.from_db(r) for r in rows]

    def get_by_id(self, id):

        row = self.fetch_one(
            "SELECT * FROM tipos_cirugia WHERE id=?",
            (id,)
        )

        return TipoCirugia.from_db(row)

    def update(self, tipo):

        query = """
        UPDATE tipos_cirugia
        SET
            nombre=?,
            descripcion=?,
            tiempo_estimado=?,
            requiere_sangre=?,
            unidades_recomendadas=?
        WHERE id=?
        """

        self.execute(
            query,
            (
                tipo.nombre,
                tipo.descripcion,
                tipo.tiempo_estimado,
                int(tipo.requiere_sangre),
                tipo.unidades_recomendadas,
                tipo.id
            )
        )

    def delete(self, id):

        self.execute(
            "DELETE FROM tipos_cirugia WHERE id=?",
            (id,)
        )