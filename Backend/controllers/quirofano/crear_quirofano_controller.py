from fastapi import HTTPException, status
from interfaces.interfacePersistencia import IRepository


class CrearQuirofanoController:

    def __init__(self, repository: IRepository):

        self.repository = repository

    def crear(self, quirofano):

        try:
            return self.repository.create(quirofano)

        except Exception:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fue posible crear el quirófano."
            )