from fastapi import APIRouter

from database.database import Database

from models.quirofano import Quirofano

from repositories.quirofano_repository import QuirofanoRepository

from controllers.quirofano.crear_quirofano_controller import CrearQuirofanoController
from controllers.quirofano.consultar_quirofano_controller import ConsultarQuirofanoController
from controllers.quirofano.actualizar_quirofano_controller import ActualizarQuirofanoController
from controllers.quirofano.eliminar_quirofano_controller import EliminarQuirofanoController

from schemas.quirofano_schema import QuirofanoSchema

router = APIRouter(
    prefix="/quirofanos",
    tags=["Quirófanos"]
)

db = Database()

repository = QuirofanoRepository(db)

crear_controller = CrearQuirofanoController(repository)
consultar_controller = ConsultarQuirofanoController(repository)
actualizar_controller = ActualizarQuirofanoController(repository)
eliminar_controller = EliminarQuirofanoController(repository)

@router.get("/")
def obtener_quirofanos():

    return [
        q.to_dict()
        for q in consultar_controller.obtener_todos()
    ]

@router.get("/{id}")
def obtener_quirofano(id: int):

    return consultar_controller.obtener_por_id(id).to_dict()

@router.post("/")
def crear_quirofano(schema: QuirofanoSchema):

    quirofano = Quirofano(
        nombre=schema.nombre,
        estado=schema.estado
    )

    return crear_controller.crear(quirofano).to_dict()

@router.put("/{id}")
def actualizar_quirofano(
    id: int,
    schema: QuirofanoSchema
):

    quirofano = Quirofano(
        id=id,
        nombre=schema.nombre,
        estado=schema.estado
    )

    return actualizar_controller.actualizar(quirofano).to_dict()

@router.delete("/{id}")
def eliminar_quirofano(id: int):

    eliminar_controller.eliminar(id)

    return {
        "mensaje": "Quirófano eliminado correctamente."
    }