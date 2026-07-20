from fastapi import HTTPException, status
from interfaces.interfacePersistencia import IRepository


class CrearTipoCirugiaController:

    def __init__(self, repository: IRepository):

        self.repository = repository

    def crear(self, tipo_cirugia):

        try:
            return self.repository.create(tipo_cirugia)

        except Exception:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fue posible crear el tipo de cirugia."
            )