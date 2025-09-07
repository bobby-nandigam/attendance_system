# db.py
from pymongo import MongoClient

MONGO_URI = "mongodb+srv://Bobby:bobby123@cluster0.kjlycat.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(MONGO_URI)
db = client["test_user"]
collection = db["data"]
