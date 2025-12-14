from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from backend.config.db import db
from backend.models.social import SocialMention, PlatformType, SentimentType
from datetime import datetime, timedelta
import random

router = APIRouter()

@router.get("/social-mentions", response_model=List[SocialMention])
async def get_social_mentions(
    platform: Optional[PlatformType] = None,
    sentiment: Optional[SentimentType] = None,
    query: Optional[str] = None,
    limit: int = 50
):
    try:
        collection = db.get_collection("social_mentions")
        
        # Check if data exists, seed if not
        if await collection.count_documents({}) == 0:
            await seed_social_mentions(collection)
        
        db_query = {}
        if platform:
            db_query["platform"] = platform.value
        if sentiment:
            db_query["sentiment"] = sentiment.value
        if query and query.strip():
            # Simple case-insensitive regex search for content
            db_query["content"] = {"$regex": query, "$options": "i"}
            
        cursor = collection.find(db_query).sort("timestamp", -1)
        mentions = await cursor.to_list(length=limit)
        return mentions
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def seed_social_mentions(collection):
    mentions = [
        {
            "platform": "twitter",
            "content": "Just tried the new AI dashboard, it's incredible! #Tech #AI",
            "author": "@tech_guru",
            "sentiment": "positive",
            "is_influencer": True,
            "timestamp": datetime.utcnow() - timedelta(hours=2)
        },
        {
            "platform": "linkedin",
            "content": "Concerns regarding data privacy in the new update need addressing.",
            "author": "Jane Doe",
            "sentiment": "negative",
            "is_influencer": False,
            "timestamp": datetime.utcnow() - timedelta(hours=5)
        },
        {
            "platform": "news",
            "content": "Company X announces partnership with Major Tech Firm.",
            "author": "TechDaily",
            "sentiment": "neutral",
            "is_influencer": True,
            "timestamp": datetime.utcnow() - timedelta(days=1)
        },
        {
            "platform": "reddit",
            "content": "Anyone else seeing latency issues today?",
            "author": "u/dev_guy",
            "sentiment": "negative",
            "is_influencer": False,
            "timestamp": datetime.utcnow() - timedelta(minutes=30)
        },
        {
            "platform": "twitter",
            "content": "Huge potential for growth in the Asian market this quarter.",
            "author": "@market_watch",
            "sentiment": "positive",
            "is_influencer": True,
            "timestamp": datetime.utcnow() - timedelta(hours=12)
        }
    ]
    await collection.insert_many(mentions)