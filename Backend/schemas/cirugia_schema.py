from pydantic import BaseModel


class CirugiaSchema(BaseModel):

    paciente_id: int

    tipo_cirugia_id: int

    quirofano_id: int

    fecha_programada: str

    prioridad: str

    creado_por: str

    observaciones: str | None = None


class CirugiaResponse(CirugiaSchema):

    id: int

    estado: str

    fecha_inicio: str | None = None

    fecha_fin: str | None = None

    class Config:
        from_attributes = True