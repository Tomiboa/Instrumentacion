from fastapi import HTTPException, status


class BancoSangreService:

    def __init__(self, banco_repository):
        self.banco_repository = banco_repository

    def verificar_disponibilidad(self, tipo_sangre, unidades):

        sangre = self.banco_repository.buscar_por_tipo(tipo_sangre)

        if sangre is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No existe ese tipo de sangre."
            )

        if sangre.unidades_disponibles < unidades:

            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="No hay suficientes unidades disponibles."
            )

        return True

    def reservar(self, tipo_sangre, unidades):

        self.banco_repository.reservar(tipo_sangre, unidades)