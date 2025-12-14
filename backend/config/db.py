from motor.motor_asyncio import AsyncIOMotorClient
from backend.config.settings import settings

class Database:
    client: AsyncIOMotorClient = None

    def connect(self):
        self.client = AsyncIOMotorClient(settings.MONGODB_URI)
        print("Connected to MongoDB")

    def close(self):
        if self.client:
            self.client.close()
            print("Disconnected from MongoDB")

    def get_db(self):
        return self.client[settings.DATABASE_NAME]

    def get_collection(self, collection_name: str):
        return self.client[settings.DATABASE_NAME][collection_name]

db = Database()