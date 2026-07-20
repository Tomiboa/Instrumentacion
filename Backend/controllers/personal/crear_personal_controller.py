from interfaces.interfacePersistencia import IRepository


class CrearPersonalController:

    def __init__(self, personal_repo: IRepository):
        self.personal_repo = personal_repo

    def crear(self, personal):

        return self.personal_repo.create(personal)