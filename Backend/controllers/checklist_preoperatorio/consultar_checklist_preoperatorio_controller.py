from fastapi import HTTPException


class ConsultarChecklistPreoperatorioController:

    def __init__(self, repository):

        self.repository = repository

    def obtener(self, cirugia_id):

        checklist = self.repository.get_by_cirugia(cirugia_id)

        if checklist is None:

            raise HTTPException(
                status_code=404,
                detail="Checklist no encontrado."
            )

        return checklist