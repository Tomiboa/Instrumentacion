class Quirofano:

    def __init__(
        self,
        id=None,
        nombre=None,
        estado=None
    ):
        self.id = id
        self.nombre = nombre
        self.estado = estado

    @classmethod
    def from_db(cls, row):

        if row is None:
            return None

        return cls(
            id=row[0],
            nombre=row[1],
            estado=row[2]
        )

    def to_dict(self):

        return {
            "id": self.id,
            "nombre": self.nombre,
            "estado": self.estado
        }