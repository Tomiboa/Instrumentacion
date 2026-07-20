class TipoCirugia:

    def __init__(
        self,
        id=None,
        nombre=None,
        descripcion=None,
        tiempo_estimado=None,
        requiere_sangre=False,
        unidades_recomendadas=0
    ):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.tiempo_estimado = tiempo_estimado
        self.requiere_sangre = requiere_sangre
        self.unidades_recomendadas = unidades_recomendadas

    @classmethod
    def from_db(cls, row):

        if row is None:
            return None

        return cls(
            id=row[0],
            nombre=row[1],
            descripcion=row[2],
            tiempo_estimado=row[3],
            requiere_sangre=bool(row[4]),
            unidades_recomendadas=row[5]
        )

    def to_dict(self):

        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "tiempo_estimado": self.tiempo_estimado,
            "requiere_sangre": self.requiere_sangre,
            "unidades_recomendadas": self.unidades_recomendadas
        }