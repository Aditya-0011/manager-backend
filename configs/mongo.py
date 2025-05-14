from motor.motor_asyncio import AsyncIOMotorClient

from utils.settings import get_settings

client = AsyncIOMotorClient(get_settings().mongo_url, maxPoolSize=10)
db = client.get_database(get_settings().mongo_db)


class MongoClient:
    @staticmethod
    def get_collection(collection: str):
        return db.get_collection(collection)
