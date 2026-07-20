from fastapi import APIRouter

from database.database import Database

from models.personal import Personal

from repositories.personal_repository import PersonalRepository

from controllers.personal.crear_personal_controller import CrearPersonalController
from controllers.personal.consultar_personal_controller import ConsultarPersonalController
from controllers.personal.actualizar_personal_controller import ActualizarPersonalController
from controllers.personal.eliminar_personal_controller import EliminarPersonalController

from schemas.personal_schema import PersonalSchema

router = APIRouter(
    prefix="/personal",
    tags=["Personal"]
)

db = Database()

repository = PersonalRepository(db)

crear_controller = CrearPersonalController(repository)
consultar_controller = ConsultarPersonalController(repository)
actualizar_controller = ActualizarPersonalController(repository)
eliminar_controller = EliminarPersonalController(repository)

@router.get("/")
def obtener_personal():

    return [
        persona.to_dict()
        for persona in consultar_controller.obtener_todos()
    ]

@router.get("/{id}")
def obtener_personal_por_id(id: int):

    return consultar_controller.obtener_por_id(id).to_dict()

@router.post("/")
def crear_personal(schema: PersonalSchema):

    personal = Personal(
        nombre=schema.nombre,
        apellido=schema.apellido,
        matricula=schema.matricula,
        profesion=schema.profesion
    )

    return crear_controller.crear(personal).to_dict()

@router.put("/{id}")
def actualizar_personal(id: int, schema: PersonalSchema):

    return actualizar_controller.actualizar(id, schema).to_dict()

@router.delete("/{id}")
def eliminar_personal(id: int):

    return eliminar_controller.eliminar(id)