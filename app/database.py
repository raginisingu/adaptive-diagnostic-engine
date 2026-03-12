from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["adaptive"]
print("Connected to MongoDB")