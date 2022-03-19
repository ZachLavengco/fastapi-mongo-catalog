from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
import os

app = FastAPI()
client = AsyncIOMotorClient(os.environ.get('MONGODB_URI', 'mongodb://localhost:27017'))
db = client['catalog']

@app.get('/health')
async def health():
    return {'ok': True}

@app.get('/items')
async def list_items():
    cursor = db.items.find({}, {'_id': 0})
    return [doc async for doc in cursor]
