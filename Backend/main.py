from fastapi import FastAPI

from routes.paciente_routes import router as paciente_router
from routes.quirofano_routes import router as quirofano_router
from routes.tipo_cirugia_routes import router as tipo_cirugia_router
from routes.personal_routes import router as personal_router
from routes.checklist_preoperatorio_routes import router as checklist_router


app = FastAPI(
    title="Sistema de Instrumentación Quirúrgica",
    description="API para la gestión integral del proceso quirúrgico.",
    version="1.0.0"
)


app.include_router(paciente_router)
app.include_router(quirofano_router)
app.include_router(tipo_cirugia_router)
app.include_router(personal_router)
app.include_router(checklist_router)


@app.get("/")
def root():
    return {
        "mensaje": "Sistema de Instrumentación Quirúrgica funcionando correctamente."
    }