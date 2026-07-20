from fastapi import HTTPException, status

from interfaces.interfacePersistencia import IRepository


class ConsultarCirugiaController:

    def __init__(self, cirugia_repo: IRepository):
        self.cirugia_repo = cirugia_repo

    def obtener_todos(self):

        return self.cirugia_repo.get_all()

    def obtener_por_id(self, id):

        cirugia = self.cirugia_repo.get_by_id(id)

        if cirugia is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cirugía no encontrada."
            )

        return cirugia