class Paciente:

    def __init__(
        self,
        id=None,
        dni="",
        nombre="",
        apellido="",
        fecha_nacimiento="",
        sexo="",
        grupo_sanguineo="",
        factor_rh="",
        alergias="",
        obra_social="",
        observaciones=""
    ):

        self.id = id
        self.dni = dni
        self.nombre = nombre
        self.apellido = apellido
        self.fecha_nacimiento = fecha_nacimiento
        self.sexo = sexo
        self.grupo_sanguineo = grupo_sanguineo
        self.factor_rh = factor_rh
        self.alergias = alergias
        self.obra_social = obra_social
        self.observaciones = observaciones


    @classmethod
    def from_db(cls, row):

        if row is None:
            return None

        return cls(
            id=row[0],
            dni=row[1],
            nombre=row[2],
            apellido=row[3],
            fecha_nacimiento=row[4],
            sexo=row[5],
            grupo_sanguineo=row[6],
            factor_rh=row[7],
            alergias=row[8],
            obra_social=row[9],
            observaciones=row[10]
        )
    
    def to_dict(self):

        return {
            "id": self.id,
            "dni": self.dni,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "fecha_nacimiento": self.fecha_nacimiento,
            "sexo": self.sexo,
            "grupo_sanguineo": self.grupo_sanguineo,
            "factor_rh": self.factor_rh,
            "alergias": self.alergias,
            "obra_social": self.obra_social,
            "observaciones": self.observaciones
        }