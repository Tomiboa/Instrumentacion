from fastapi import HTTPException

from interfaces.interfacePersistencia import IRepository


class EliminarPacienteController:

    def __init__(self, paciente_repo: IRepository):
        self.paciente_repo = paciente_repo

    def eliminar(self, id):

        paciente = self.paciente_repo.get_by_id(id)

        if paciente is None:
            raise HTTPException(
                status_code=404,
                detail="Paciente no encontrado"
            )

        self.paciente_repo.delete(id)

        return {"mensaje": "Paciente eliminado correctamente"}