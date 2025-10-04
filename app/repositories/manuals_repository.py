from app.models.manuals import ManualsDocument


class ManualsRepository:
    def __init__(self, collection):
        self.collection = collection

    def insert_manual(self, manual: ManualsDocument):
        return self.collection.insert_one(manual.model_dump())

    def get_manual_by_id(self, manual_id: str):
        return self.collection.find_one({"manual_id": manual_id})

    def list_manuals(self):
        return list(self.collection.find({}, {"_id": 0}))
