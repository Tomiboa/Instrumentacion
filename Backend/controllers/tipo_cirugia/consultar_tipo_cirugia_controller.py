from fastapi import HTTPException, status
from interfaces.interfacePersistencia import IRepository


class ConsultarTipoCirugiaController:

    def __init__(self, repository: IRepository):

        self.repository = repository

    def obtener_todos(self):

        return self.repository.get_all()

    def obtener_por_id(self, id):

        tipo_cirugia = self.repository.get_by_id(id)

        if tipo_cirugia is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Quirófano no encontrado."
            )

        return tipo_cirugia