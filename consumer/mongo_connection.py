from bson.objectid import ObjectId
from pymongo import MongoClient
from dotenv import load_dotenv
import os



load_dotenv()
mongo_uri = os.getenv("MONGO_URI")
mongo_db_name = os.getenv("MONGO_DATABASE_NAME")
mongo_coll_name = os.getenv("MONGO_COLLECTION_NAME")

try:
    client = MongoClient(mongo_uri)
    access_to_mongo_coll = client[mongo_db_name][mongo_coll_name]
except Exception as e:
    raise Exception("Failed connecting to MongoDB")


def insert_to_mongo(doc: dict):
    access_to_mongo_coll.insert_one(doc)
    return doc