class ChecklistService:

    def __init__(self, checklist_repository):
        self.checklist_repository = checklist_repository

    def crear_checklist(self, cirugia_id):

        return self.checklist_repository.create_default(cirugia_id)