from fastapi import HTTPException, status

from models.personal import Personal
from interfaces.interfacePersistencia import IRepository


class ActualizarPersonalController:

    def __init__(self, personal_repo: IRepository):
        self.personal_repo = personal_repo

    def actualizar(self, id, personal_data):

        personal = self.personal_repo.get_by_id(id)

        if personal is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Personal no encontrado"
            )

        nuevo = Personal(
            id=id,
            nombre=personal_data.nombre,
            apellido=personal_data.apellido,
            matricula=personal_data.matricula,
            profesion=personal_data.profesion
        )

        self.personal_repo.update(nuevo)

        return nuevo