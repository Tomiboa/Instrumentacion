from fastapi import HTTPException, status

from interfaces.interfacePersistencia import IRepository


class EliminarPersonalController:

    def __init__(self, personal_repo: IRepository):
        self.personal_repo = personal_repo

    def eliminar(self, id):

        personal = self.personal_repo.get_by_id(id)

        if personal is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Personal no encontrado"
            )

        self.personal_repo.delete(id)

        return {
            "mensaje": "Personal eliminado correctamente"
        }