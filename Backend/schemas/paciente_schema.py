from pydantic import BaseModel


class PacienteSchema(BaseModel):

    dni: str
    nombre: str
    apellido: str
    fecha_nacimiento: str
    sexo: str
    grupo_sanguineo: str
    factor_rh: str
    alergias: str
    obra_social: str
    observaciones: str


class PacienteResponse(PacienteSchema):

    id: int

    class Config:
        from_attributes = True