from fastapi import HTTPException, status


class TipoCirugiaService:

    def __init__(self, tipo_repository):
        self.tipo_repository = tipo_repository

    def obtener_por_id(self, tipo_id):

        tipo = self.tipo_repository.get_by_id(tipo_id)

        if tipo is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="El tipo de cirugía no existe."
            )

        return tipo

    def validar_tipo(self, tipo_id):

        return self.obtener_por_id(tipo_id)

    def requiere_sangre(self, tipo_id):

        tipo = self.obtener_por_id(tipo_id)

        return tipo.requiere_sangre == 1