from fastapi import HTTPException, status


class EliminarCirugiaController:

    def __init__(self, cirugia_repo):
        self.cirugia_repo = cirugia_repo

    def eliminar(self, id):

        cirugia = self.cirugia_repo.get_by_id(id)

        if cirugia is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cirugía no encontrada."
            )

        self.cirugia_repo.delete(id)

        return {
            "mensaje": "Cirugía eliminada correctamente."
        }