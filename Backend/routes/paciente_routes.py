from fastapi import APIRouter

from database.database import Database

from models.paciente import Paciente

from repositories.paciente_repository import PacienteRepository

from controllers.paciente.crear_paciente_controller import CrearPacienteController
from controllers.paciente.consultar_paciente_controller import ConsultarPacienteController
from controllers.paciente.actualizar_paciente_controller import ActualizarPacienteController
from controllers.paciente.eliminar_paciente_controller import EliminarPacienteController

from schemas.paciente_schema import PacienteSchema

router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)

db = Database()

repository = PacienteRepository(db)

crear_controller = CrearPacienteController(repository)
consultar_controller = ConsultarPacienteController(repository)
actualizar_controller = ActualizarPacienteController(repository)
eliminar_controller = EliminarPacienteController(repository)

@router.get("/")
def obtener_pacientes():
    return [
        paciente.to_dict()
        for paciente in consultar_controller.obtener_todos()
    ]

@router.get("/{id}")
def obtener_paciente(id: int):
    return consultar_controller.obtener_por_id(id).to_dict()

@router.post("/")
def crear_paciente(schema: PacienteSchema):

    paciente = Paciente(
        dni=schema.dni,
        nombre=schema.nombre,
        apellido=schema.apellido,
        fecha_nacimiento=schema.fecha_nacimiento,
        sexo=schema.sexo,
        grupo_sanguineo=schema.grupo_sanguineo,
        factor_rh=schema.factor_rh,
        alergias=schema.alergias,
        obra_social=schema.obra_social,
        observaciones=schema.observaciones
    )

    return crear_controller.crear(paciente).to_dict()

@router.put("/{id}")
def actualizar_paciente(id: int, schema: PacienteSchema):

    paciente = Paciente(
        id=id,
        dni=schema.dni,
        nombre=schema.nombre,
        apellido=schema.apellido,
        fecha_nacimiento=schema.fecha_nacimiento,
        sexo=schema.sexo,
        grupo_sanguineo=schema.grupo_sanguineo,
        factor_rh=schema.factor_rh,
        alergias=schema.alergias,
        obra_social=schema.obra_social,
        observaciones=schema.observaciones
    )

    return actualizar_controller.actualizar(paciente).to_dict()

@router.delete("/{id}")
def eliminar_paciente(id: int):

    eliminar_controller.eliminar(id)

    return {
        "mensaje": "Paciente eliminado correctamente."
    }