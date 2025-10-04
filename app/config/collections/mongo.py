from app.config.db.mongo import db


class MongoCollections:
    MANUALS = "manuals"
    USERS = "users"
    LOGS = "logs"


manuals_collection = db[MongoCollections.MANUALS]
users_collection = db[MongoCollections.USERS]
logs_collection = db[MongoCollections.LOGS]
