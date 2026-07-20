from fastapi import HTTPException, status

from interfaces.interfacePersistencia import IRepository


class ConsultarPersonalController:

    def __init__(self, personal_repo: IRepository):
        self.personal_repo = personal_repo

    def obtener_todos(self):

        return self.personal_repo.get_all()

    def obtener_por_id(self, id):

        personal = self.personal_repo.get_by_id(id)

        if personal is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Personal no encontrado"
            )

        return personal