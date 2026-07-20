class ActualizarChecklistPreoperatorioController:

    def __init__(self, repository):

        self.repository = repository

    def actualizar(self, checklist):

        return self.repository.update(checklist)