from config.config import settings
from pymongo import MongoClient

client = MongoClient(settings.DB_CONNECTION)
db = client[settings.DB_NAME]

blog_collections = db["blogs"]
user_collections = db["users"]
