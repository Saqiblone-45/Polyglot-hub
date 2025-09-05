# backend/app/models/db.py
import os
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URI)
db = client['polyglot_hub']

posts = db.posts
insights = db.insights
alerts = db.alerts