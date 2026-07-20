from fastapi import HTTPException, status

from models.paciente import Paciente
from interfaces.interfacePersistencia import IRepository


class CrearPacienteController:

    def __init__(self, paciente_repo: IRepository):
        self.paciente_repo = paciente_repo

    def crear_paciente(self, paciente_data):

        paciente = Paciente(
            dni=paciente_data.dni,
            nombre=paciente_data.nombre,
            apellido=paciente_data.apellido,
            fecha_nacimiento=paciente_data.fecha_nacimiento,
            sexo=paciente_data.sexo,
            grupo_sanguineo=paciente_data.grupo_sanguineo,
            factor_rh=paciente_data.factor_rh,
            alergias=paciente_data.alergias,
            obra_social=paciente_data.obra_social,
            observaciones=paciente_data.observaciones
        )

        self.paciente_repo.create(paciente)

        return {"mensaje": "Paciente creado correctamente"}