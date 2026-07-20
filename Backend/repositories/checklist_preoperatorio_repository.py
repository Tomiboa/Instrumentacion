from repositories.repository_base import RepositoryBase
from models.checklist_preoperatorio import ChecklistPreoperatorio


class ChecklistPreoperatorioRepository(RepositoryBase):

    def create_default(self, cirugia_id):

        query = """
        INSERT INTO checklist_preoperatorio(

            cirugia_id,

            identidad_verificada,
            consentimiento_firmado,
            sitio_marcado,
            ayuno_correcto,
            alergias_confirmadas,
            estudios_completos,
            sangre_confirmada,
            observaciones

        )
        VALUES(?,?,?,?,?,?,?,?,?)
        """

        cursor = self.execute(
            query,
            (
                cirugia_id,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                ""
            )
        )

        return cursor.lastrowid

    def get_by_cirugia(self, cirugia_id):

        query = """
        SELECT *
        FROM checklist_preoperatorio
        WHERE cirugia_id=?
        """

        row = self.fetch_one(query, (cirugia_id,))

        return ChecklistPreoperatorio.from_db(row)

    def update(self, checklist):

        query = """
        UPDATE checklist_preoperatorio

        SET

        identidad_verificada=?,
        consentimiento_firmado=?,
        sitio_marcado=?,
        ayuno_correcto=?,
        alergias_confirmadas=?,
        estudios_completos=?,
        sangre_confirmada=?,
        observaciones=?

        WHERE cirugia_id=?
        """

        self.execute(
            query,
            (
                int(checklist.identidad_verificada),
                int(checklist.consentimiento_firmado),
                int(checklist.sitio_marcado),
                int(checklist.ayuno_correcto),
                int(checklist.alergias_confirmadas),
                int(checklist.estudios_completos),
                int(checklist.sangre_confirmada),
                checklist.observaciones,
                checklist.cirugia_id
            )
        )

        return checklist