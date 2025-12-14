from fastapi import APIRouter, Depends
from typing import List
from backend.config.db import db
from backend.routes.auth import get_current_user
from backend.models.user import UserInDB
from backend.models.market import MarketTrend, CompetitorActivity
from datetime import datetime

router = APIRouter()

@router.get("/market/trends", response_model=List[MarketTrend])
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

@router.get("/market/sentiment")
async def get_sentiment_analysis(current_user: UserInDB = Depends(get_current_user)):
    try:
        collection = db.get_collection("social_mentions")
        
        # Check if we have any data
        if await collection.count_documents({}) == 0:
            # We can't easily seed from here without circular imports or code duplication
            # so we'll just return empty/zeros if no data
            return {
                "positive": 0,
                "neutral": 0,
                "negative": 0,
                "total": 0
            }
            
        pipeline = [
            {"$group": {"_id": "$sentiment", "count": {"$sum": 1}}}
        ]
        
        results = await collection.aggregate(pipeline).to_list(length=None)
        
        sentiment_counts = {
            "positive": 0,
            "neutral": 0,
            "negative": 0
        }
        
        total = 0
        for r in results:
            if r["_id"] in sentiment_counts:
                sentiment_counts[r["_id"]] = r["count"]
                total += r["count"]
                
        return {
            **sentiment_counts,
            "total": total
        }
    except Exception as e:
        # Return empty structure on error
        return {
            "positive": 0,
            "neutral": 0,
            "negative": 0,
            "total": 0
        }

@router.get("/competitors", response_model=List[CompetitorActivity])
async def get_competitors(current_user: UserInDB = Depends(get_current_user)):
    collection = db.get_collection("competitors")
    
    if await collection.count_documents({}) == 0:
        initial_data = [
            {
                "name": "TechGiant Inc.",
                "action": "Launched AI Suite",
                "impact": "High",
                "date": "2024-03-15"
            },
            {
                "name": "CloudNine Solutions",
                "action": "Price Reduction",
                "impact": "Medium",
                "date": "2024-03-18"
            },
            {
                "name": "SecureNet",
                "action": "Partnership with BigBank",
                "impact": "High",
                "date": "2024-03-20"
            },
            {
                "name": "DataFlow Systems",
                "action": "New Analytics Dashboard",
                "impact": "Low",
                "date": "2024-03-22"
            }
        ]
        await collection.insert_many(initial_data)
    
    competitors = await collection.find().to_list(length=100)
    return competitors