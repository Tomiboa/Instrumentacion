from fastapi import HTTPException, status
from interfaces.interfacePersistencia import IRepository


class ActualizarTipoCirugiaController:

    def __init__(self, repository: IRepository):

        self.repository = repository

    def actualizar(self, tipo_cirugia):

        if self.repository.get_by_id(tipo_cirugia.id) is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Quirófano no encontrado."
            )

        self.repository.update(tipo_cirugia)

        return tipo_cirugia