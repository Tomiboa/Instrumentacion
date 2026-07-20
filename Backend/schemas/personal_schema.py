from pydantic import BaseModel


class PersonalSchema(BaseModel):

    nombre: str
    apellido: str
    matricula: str
    profesion: str


class PersonalResponse(PersonalSchema):

    id: int

    class Config:
        from_attributes = True