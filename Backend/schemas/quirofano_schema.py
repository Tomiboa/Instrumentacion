from pydantic import BaseModel


class QuirofanoSchema(BaseModel):

    nombre: str
    estado: str


class QuirofanoResponse(QuirofanoSchema):

    id: int

    class Config:
        from_attributes = True