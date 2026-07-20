class Personal:

    def __init__(
        self,
        id=None,
        nombre=None,
        apellido=None,
        matricula=None,
        profesion=None
    ):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.matricula = matricula
        self.profesion = profesion

    @classmethod
    def from_db(cls, row):

        if row is None:
            return None

        return cls(
            id=row[0],
            nombre=row[1],
            apellido=row[2],
            matricula=row[3],
            profesion=row[4]
        )

    def to_dict(self):

        return {
            "id": self.id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "matricula": self.matricula,
            "profesion": self.profesion
        }