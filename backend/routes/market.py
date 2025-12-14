from fastapi import APIRouter, Depends
from typing import List
from backend.config.db import db
from backend.routes.auth import get_current_user
from backend.models.user import UserInDB
from backend.models.market import MarketTrend
from datetime import datetime

router = APIRouter()

@router.get("/market-trends", response_model=List[MarketTrend])
async def get_market_trends(current_user: UserInDB = Depends(get_current_user)):
    collection = db.get_collection("market_trends")
    
    # Check if we have any data
    count = await collection.count_documents({})
    
    if count == 0:
        # Seed initial data
        initial_data = [
            {"category": "Generative AI", "value": 92.5, "change": 15.2, "timestamp": datetime.utcnow()},
            {"category": "Cloud Computing", "value": 78.3, "change": 5.4, "timestamp": datetime.utcnow()},
            {"category": "Cybersecurity", "value": 85.0, "change": 8.7, "timestamp": datetime.utcnow()},
            {"category": "Data Analytics", "value": 62.1, "change": -2.3, "timestamp": datetime.utcnow()},
            {"category": "IoT Devices", "value": 45.6, "change": 1.2, "timestamp": datetime.utcnow()},
            {"category": "Blockchain", "value": 38.9, "change": -5.6, "timestamp": datetime.utcnow()},
            {"category": "5G Adoption", "value": 72.4, "change": 10.1, "timestamp": datetime.utcnow()},
        ]
        await collection.insert_many(initial_data)
        
    trends = await collection.find().to_list(length=100)
    return trends