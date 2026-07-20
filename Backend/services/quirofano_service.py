from fastapi import HTTPException, status


class QuirofanoService:

    def __init__(self, quirofano_repository):
        self.quirofano_repository = quirofano_repository

    def obtener_por_id(self, quirofano_id):

        quirofano = self.quirofano_repository.get_by_id(quirofano_id)

        if quirofano is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="El quirófano no existe."
            )

        return quirofano

    def validar_quirofano(self, quirofano_id):

        return self.obtener_por_id(quirofano_id)

    # Más adelante
    def verificar_disponibilidad(self, quirofano_id, fecha_programada):

        return True