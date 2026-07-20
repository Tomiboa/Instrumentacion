from fastapi import HTTPException, status
from interfaces.interfacePersistencia import IRepository


class ActualizarQuirofanoController:

    def __init__(self, repository: IRepository):

        self.repository = repository

    def actualizar(self, quirofano):

        if self.repository.get_by_id(quirofano.id) is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Quirófano no encontrado."
            )

        self.repository.update(quirofano)

        return quirofano