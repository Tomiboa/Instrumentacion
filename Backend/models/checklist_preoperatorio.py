class ChecklistPreoperatorio:

    def __init__(
        self,
        id=None,
        cirugia_id=None,
        identidad_verificada=False,
        consentimiento_firmado=False,
        sitio_marcado=False,
        ayuno_correcto=False,
        alergias_confirmadas=False,
        estudios_completos=False,
        sangre_confirmada=False,
        observaciones=None
    ):

        self.id = id
        self.cirugia_id = cirugia_id
        self.identidad_verificada = identidad_verificada
        self.consentimiento_firmado = consentimiento_firmado
        self.sitio_marcado = sitio_marcado
        self.ayuno_correcto = ayuno_correcto
        self.alergias_confirmadas = alergias_confirmadas
        self.estudios_completos = estudios_completos
        self.sangre_confirmada = sangre_confirmada
        self.observaciones = observaciones

    @classmethod
    def from_db(cls, row):

        if row is None:
            return None

        return cls(
            id=row[0],
            cirugia_id=row[1],
            identidad_verificada=bool(row[2]),
            consentimiento_firmado=bool(row[3]),
            sitio_marcado=bool(row[4]),
            ayuno_correcto=bool(row[5]),
            alergias_confirmadas=bool(row[6]),
            estudios_completos=bool(row[7]),
            sangre_confirmada=bool(row[8]),
            observaciones=row[9]
        )

    def to_dict(self):

        return {
            "id": self.id,
            "cirugia_id": self.cirugia_id,
            "identidad_verificada": self.identidad_verificada,
            "consentimiento_firmado": self.consentimiento_firmado,
            "sitio_marcado": self.sitio_marcado,
            "ayuno_correcto": self.ayuno_correcto,
            "alergias_confirmadas": self.alergias_confirmadas,
            "estudios_completos": self.estudios_completos,
            "sangre_confirmada": self.sangre_confirmada,
            "observaciones": self.observaciones
        }