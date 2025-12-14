from fastapi import APIRouter, Depends
from typing import List
from backend.config.db import db
from backend.routes.auth import get_current_user
from backend.models.user import UserInDB
from backend.models.partner import PartnerAlignment, EngagementLevel
from datetime import datetime

router = APIRouter()

@router.get("/partners", response_model=List[PartnerAlignment])
async def get_partners(current_user: UserInDB = Depends(get_current_user)):
    collection = db.get_collection("partner_alignments")
    
    # Check if we have any data
    count = await collection.count_documents({})
    
    if count == 0:
        # Seed initial data
        initial_data = [
            {
                "partner_name": "TechCorp Solutions",
                "satisfaction_score": 88,
                "alignment_score": 92,
                "engagement_level": EngagementLevel.HIGH.value,
                "last_updated": datetime.utcnow()
            },
            {
                "partner_name": "Innovate Systems",
                "satisfaction_score": 75,
                "alignment_score": 68,
                "engagement_level": EngagementLevel.MEDIUM.value,
                "last_updated": datetime.utcnow()
            },
            {
                "partner_name": "Global Data Inc",
                "satisfaction_score": 95,
                "alignment_score": 97,
                "engagement_level": EngagementLevel.HIGH.value,
                "last_updated": datetime.utcnow()
            },
            {
                "partner_name": "Alpha Networks",
                "satisfaction_score": 45,
                "alignment_score": 52,
                "engagement_level": EngagementLevel.LOW.value,
                "last_updated": datetime.utcnow()
            },
             {
                "partner_name": "Future Vision",
                "satisfaction_score": 82,
                "alignment_score": 85,
                "engagement_level": EngagementLevel.HIGH.value,
                "last_updated": datetime.utcnow()
            }
        ]
        await collection.insert_many(initial_data)
        
    partners = await collection.find().to_list(length=100)
    return partners