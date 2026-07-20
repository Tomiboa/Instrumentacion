class CrearChecklistPreoperatorioController:

    def __init__(self, repository):

        self.repository = repository

    def crear(self, cirugia_id):

        return self.repository.create_default(cirugia_id)