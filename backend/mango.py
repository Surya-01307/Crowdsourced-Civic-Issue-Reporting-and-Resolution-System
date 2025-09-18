from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "civic_app"

client = AsyncIOMotorClient(MONGO_URI)
mongo_db = client[MONGO_DB_NAME]
complaints_collection = mongo_db["complaints"]
