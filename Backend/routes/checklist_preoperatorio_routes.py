from fastapi import APIRouter

from database.database import Database

from models.checklist_preoperatorio import ChecklistPreoperatorio

from repositories.checklist_preoperatorio_repository import ChecklistPreoperatorioRepository

from controllers.checklist_preoperatorio.crear_checklist_preoperatorio_controller import CrearChecklistPreoperatorioController
from controllers.checklist_preoperatorio.consultar_checklist_preoperatorio_controller import ConsultarChecklistPreoperatorioController
from controllers.checklist_preoperatorio.actualizar_checklist_preoperatorio_controller import ActualizarChecklistPreoperatorioController

from schemas.checklist_preoperatorio_schema import ChecklistPreoperatorioSchema

router = APIRouter(
    prefix="/checklistPreoperatorio",
    tags=["Checklist Preoperatorio"]
)

db = Database()

repository = ChecklistPreoperatorioRepository(db)

crear_controller = CrearChecklistPreoperatorioController(repository)
consultar_controller = ConsultarChecklistPreoperatorioController(repository)
actualizar_controller = ActualizarChecklistPreoperatorioController(repository)

@router.get("/{cirugia_id}")
def obtener_checklist(cirugia_id: int):

    checklist = consultar_controller.obtener(cirugia_id)

    return checklist.to_dict()

@router.put("/{cirugia_id}")
def actualizar_checklist(
    cirugia_id: int,
    schema: ChecklistPreoperatorioSchema
):

    checklist = ChecklistPreoperatorio(

        cirugia_id=cirugia_id,

        identidad_verificada=schema.identidad_verificada,

        consentimiento_firmado=schema.consentimiento_firmado,

        sitio_marcado=schema.sitio_marcado,

        ayuno_correcto=schema.ayuno_correcto,

        alergias_confirmadas=schema.alergias_confirmadas,

        estudios_completos=schema.estudios_completos,

        sangre_confirmada=schema.sangre_confirmada,

        observaciones=schema.observaciones
    )

    return actualizar_controller.actualizar(checklist).to_dict()