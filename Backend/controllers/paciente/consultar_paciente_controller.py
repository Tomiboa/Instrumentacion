from fastapi import HTTPException, status

from interfaces.interfacePersistencia import IRepository


class ConsultarPacienteController:

    def __init__(self, paciente_repo: IRepository):
        self.paciente_repo = paciente_repo

    def obtener_pacientes(self):

        pacientes = self.paciente_repo.get_all()

        return pacientes

    def obtener_paciente_por_id(self, id):

        paciente = self.paciente_repo.get_by_id(id)

        if paciente is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Paciente no encontrado"
            )

        return paciente