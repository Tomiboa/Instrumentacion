from interfaces.interfacePersistencia import IRepository


class RepositoryBase(IRepository):

    def __init__(self, db):
        self.db = db

    def execute(self, query, params=()):
        return self.db.execute(query, params)

    def fetch_one(self, query, params=()):
        return self.execute(query, params).fetchone()

    def fetch_all(self, query, params=()):
        return self.execute(query, params).fetchall()