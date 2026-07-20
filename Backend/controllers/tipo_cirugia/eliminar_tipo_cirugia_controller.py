from fastapi import HTTPException, status
from interfaces.interfacePersistencia import IRepository


class EliminarTipoCirugiaController:

    def __init__(self, repository: IRepository):

        self.repository = repository

    def eliminar(self, id):

        if self.repository.get_by_id(id) is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tipo de Cirugia no encontrado."
            )

        self.repository.delete(id)