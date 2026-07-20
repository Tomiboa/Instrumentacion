from pydantic import BaseModel


class TipoCirugiaSchema(BaseModel):

    nombre: str
    descripcion: str
    tiempo_estimado: int
    requiere_sangre: bool
    unidades_recomendadas: int


class TipoCirugiaResponse(TipoCirugiaSchema):

    id: int

    class Config:
        from_attributes = True