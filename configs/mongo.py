from motor.motor_asyncio import AsyncIOMotorClient
from functools import lru_cache

from configs.config import Settings

@lru_cache
def get_settings():
    return Settings()

client = AsyncIOMotorClient(get_settings().mongo_url)
db = client.get_database(get_settings().mongo_db)

class mongo_client:
    @staticmethod
    def get_collection(collection: str):
        return db.get_collection(collection)