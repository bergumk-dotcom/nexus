from fastapi import APIRouter, HTTPException, Body
from typing import List
from backend.config.db import db
from backend.models.risk import Risk, RiskSeverity, RiskStatus, RiskUpdate
from datetime import datetime, timedelta
from bson import ObjectId

router = APIRouter()

@router.get("/risks", response_model=List[Risk])
async def get_risks():
    try:
        collection = db.get_collection("risks")
        
        # Check if data exists, seed if not
        if await collection.count_documents({}) == 0:
            await seed_risks(collection)
        
        cursor = collection.find({}).sort("timestamp", -1)
        risks = await cursor.to_list(length=100)
        return risks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/risks/statistics")
async def get_risk_statistics():
    try:
        collection = db.get_collection("risks")
        
        if await collection.count_documents({}) == 0:
            await seed_risks(collection)

        pipeline = [
            {
                "$facet": {
                    "total": [{"$count": "count"}],
                    "by_severity": [{"$group": {"_id": "$severity", "count": {"$sum": 1}}}],
                    "by_status": [{"$group": {"_id": "$status", "count": {"$sum": 1}}}],
                    "by_category": [{"$group": {"_id": "$category", "count": {"$sum": 1}}}],
                    "open_critical": [
                        {"$match": {"status": "open", "severity": "critical"}},
                        {"$count": "count"}
                    ],
                    "open_high": [
                        {"$match": {"status": "open", "severity": "high"}},
                        {"$count": "count"}
                    ]
                }
            }
        ]
        
        result = await collection.aggregate(pipeline).to_list(length=1)
        stats = result[0]
        
        # Helper to format groups
        def format_group(items, keys):
            data = {item["_id"]: item["count"] for item in items}
            # Lowercase keys for categories if needed, but let's assume seed data is correct or match keys
            # For category, frontend expects lowercase keys
            normalized_data = {}
            for k, v in data.items():
                normalized_data[k.lower() if isinstance(k, str) else k] = v
            
            result = {}
            for k in keys:
                result[k] = normalized_data.get(k, 0)
            return result

        response = {
            "total": stats["total"][0]["count"] if stats["total"] else 0,
            "by_severity": format_group(stats["by_severity"], ["low", "medium", "high", "critical"]),
            "by_status": format_group(stats["by_status"], ["open", "investigating", "mitigating", "in-progress", "resolved", "false_positive"]),
            "by_category": format_group(stats["by_category"], ["reputation", "compliance", "security", "operational"]),
            "open_critical": stats["open_critical"][0]["count"] if stats["open_critical"] else 0,
            "open_high": stats["open_high"][0]["count"] if stats["open_high"] else 0
        }
        
        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/risks", response_model=Risk)
async def create_risk(risk: Risk):
    try:
        collection = db.get_collection("risks")
        risk_dict = risk.model_dump(by_alias=True, exclude=["id"])
        
        # Ensure timestamp is set if not provided (though model has default factory)
        if "timestamp" not in risk_dict:
            risk_dict["timestamp"] = datetime.utcnow()
            
        new_risk = await collection.insert_one(risk_dict)
        created_risk = await collection.find_one({"_id": new_risk.inserted_id})
        return created_risk
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.patch("/risks/{id}", response_model=Risk)
async def update_risk(id: str, risk_update: RiskUpdate):
    try:
        collection = db.get_collection("risks")
        
        if not ObjectId.is_valid(id):
             raise HTTPException(status_code=400, detail="Invalid ID format")

        update_data = {k: v for k, v in risk_update.model_dump().items() if v is not None}
        
        if not update_data:
            # If no fields provided, just return the existing object or 400.
            # Returning existing object is safer.
            existing_risk = await collection.find_one({"_id": ObjectId(id)})
            if not existing_risk:
                raise HTTPException(status_code=404, detail="Risk not found")
            return existing_risk

        result = await collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Risk not found")
            
        updated_risk = await collection.find_one({"_id": ObjectId(id)})
        return updated_risk
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def seed_risks(collection):
    risks = [
        {
            "title": "GDPR Compliance Breach",
            "description": "Potential non-compliance issue detected in user data processing module.",
            "severity": "critical",
            "category": "compliance",
            "status": "open",
            "timestamp": datetime.utcnow() - timedelta(days=1)
        },
        {
            "title": "API Rate Limit Threshold",
            "description": "Approaching 80% of daily quota for Social Media API.",
            "severity": "medium",
            "category": "operational",
            "status": "investigating",
            "timestamp": datetime.utcnow() - timedelta(hours=4)
        },
        {
            "title": "Vendor Security Assessment",
            "description": "Annual security audit pending for Cloud Provider X.",
            "severity": "high",
            "category": "security",
            "status": "open",
            "timestamp": datetime.utcnow() - timedelta(days=5)
        },
        {
            "title": "Model Bias Detected",
            "description": "Sentiment analysis showing slight skew in non-English texts.",
            "severity": "medium",
            "category": "reputation",
            "status": "resolved",
            "timestamp": datetime.utcnow() - timedelta(weeks=1)
        }
    ]
    await collection.insert_many(risks)