from fastapi import APIRouter, HTTPException
from typing import List
from backend.config.db import db
from backend.models.investment import AIInvestment
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/investments", response_model=List[AIInvestment])
async def get_investments():
    try:
        collection = db.get_collection("ai_investments")
        
        # Check if data exists, seed if not
        if await collection.count_documents({}) == 0:
            await seed_investments(collection)
        
        cursor = collection.find({}).sort("investment_amount", -1)
        investments = await cursor.to_list(length=100)
        return investments
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def seed_investments(collection):
    investments = [
        {
            "technology": "Generative AI Models",
            "investment_amount": 2500000.0,
            "roi": 15.5,
            "maturity_level": "Early Adoption",
            "timestamp": datetime.utcnow() - timedelta(days=30)
        },
        {
            "technology": "Computer Vision Systems",
            "investment_amount": 1200000.0,
            "roi": 8.2,
            "maturity_level": "Mature",
            "timestamp": datetime.utcnow() - timedelta(days=60)
        },
        {
            "technology": "NLP Chatbots",
            "investment_amount": 850000.0,
            "roi": 12.0,
            "maturity_level": "Growth",
            "timestamp": datetime.utcnow() - timedelta(days=15)
        },
        {
            "technology": "Predictive Analytics",
            "investment_amount": 3000000.0,
            "roi": 18.0,
            "maturity_level": "Growth",
            "timestamp": datetime.utcnow() - timedelta(days=45)
        },
        {
            "technology": "Robotic Process Automation",
            "investment_amount": 500000.0,
            "roi": 5.5,
            "maturity_level": "Mature",
            "timestamp": datetime.utcnow() - timedelta(days=90)
        }
    ]
    await collection.insert_many(investments)