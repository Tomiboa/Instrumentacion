from pydantic import BaseModel


class ChecklistPreoperatorioSchema(BaseModel):

    identidad_verificada: bool

    consentimiento_firmado: bool

    sitio_marcado: bool

    ayuno_correcto: bool

    alergias_confirmadas: bool

    estudios_completos: bool

    sangre_confirmada: bool

    observaciones: str | None = None