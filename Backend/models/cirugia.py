class Cirugia:

    def __init__(
        self,
        id=None,
        paciente_id=None,
        tipo_cirugia_id=None,
        quirofano_id=None,
        fecha_programada=None,
        fecha_inicio=None,
        fecha_fin=None,
        estado=None,
        prioridad=None,
        creado_por=None,
        observaciones=None
    ):

        self.id = id
        self.paciente_id = paciente_id
        self.tipo_cirugia_id = tipo_cirugia_id
        self.quirofano_id = quirofano_id
        self.fecha_programada = fecha_programada
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.estado = estado
        self.prioridad = prioridad
        self.creado_por = creado_por
        self.observaciones = observaciones

    @classmethod
    def from_db(cls, row):

        if row is None:
            return None

        return cls(
            id=row[0],
            paciente_id=row[1],
            tipo_cirugia_id=row[2],
            quirofano_id=row[3],
            fecha_programada=row[4],
            fecha_inicio=row[5],
            fecha_fin=row[6],
            estado=row[7],
            prioridad=row[8],
            creado_por=row[9],
            observaciones=row[10]
        )

    def to_dict(self):

        return {
            "id": self.id,
            "paciente_id": self.paciente_id,
            "tipo_cirugia_id": self.tipo_cirugia_id,
            "quirofano_id": self.quirofano_id,
            "fecha_programada": self.fecha_programada,
            "fecha_inicio": self.fecha_inicio,
            "fecha_fin": self.fecha_fin,
            "estado": self.estado,
            "prioridad": self.prioridad,
            "creado_por": self.creado_por,
            "observaciones": self.observaciones
        }