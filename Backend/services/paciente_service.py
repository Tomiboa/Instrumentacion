from fastapi import HTTPException, status


class PacienteService:

    def __init__(self, paciente_repository):
        self.paciente_repository = paciente_repository

    def obtener_por_id(self, paciente_id):

        paciente = self.paciente_repository.get_by_id(paciente_id)

        if paciente is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="El paciente no existe."
            )

        return paciente

    def validar_paciente(self, paciente_id):

        return self.obtener_por_id(paciente_id)