from fastapi import APIRouter

from database.database import Database

from models.tipo_cirugia import TipoCirugia

from repositories.tipo_cirugia_repository import TipoCirugiaRepository

from controllers.tipo_cirugia.crear_tipo_cirugia_controller import CrearTipoCirugiaController
from controllers.tipo_cirugia.consultar_tipo_cirugia_controller import ConsultarTipoCirugiaController
from controllers.tipo_cirugia.actualizar_tipo_cirugia_controller import ActualizarTipoCirugiaController
from controllers.tipo_cirugia.eliminar_tipo_cirugia_controller import EliminarTipoCirugiaController

from schemas.tipo_cirugia_schema import TipoCirugiaSchema


router = APIRouter(
    prefix="/tipos-cirugia",
    tags=["Tipos de Cirugía"]
)

db = Database()

repository = TipoCirugiaRepository(db)

crear_controller = CrearTipoCirugiaController(repository)
consultar_controller = ConsultarTipoCirugiaController(repository)
actualizar_controller = ActualizarTipoCirugiaController(repository)
eliminar_controller = EliminarTipoCirugiaController(repository)


@router.get("/")
def obtener_tipos_cirugia():

    return [
        tipo.to_dict()
        for tipo in consultar_controller.obtener_todos()
    ]


@router.get("/{id}")
def obtener_tipo_cirugia(id: int):

    return consultar_controller.obtener_por_id(id).to_dict()


@router.post("/")
def crear_tipo_cirugia(schema: TipoCirugiaSchema):

    tipo = TipoCirugia(
        nombre=schema.nombre,
        descripcion=schema.descripcion,
        tiempo_estimado=schema.tiempo_estimado,
        requiere_sangre=schema.requiere_sangre,
        unidades_recomendadas=schema.unidades_recomendadas
    )

    return crear_controller.crear(tipo).to_dict()


@router.put("/{id}")
def actualizar_tipo_cirugia(
    id: int,
    schema: TipoCirugiaSchema
):

    tipo = TipoCirugia(
        id=id,
        nombre=schema.nombre,
        descripcion=schema.descripcion,
        tiempo_estimado=schema.tiempo_estimado,
        requiere_sangre=schema.requiere_sangre,
        unidades_recomendadas=schema.unidades_recomendadas
    )

    return actualizar_controller.actualizar(tipo).to_dict()


@router.delete("/{id}")
def eliminar_tipo_cirugia(id: int):

    eliminar_controller.eliminar(id)

    return {
        "mensaje": "Tipo de cirugía eliminado correctamente."
    }