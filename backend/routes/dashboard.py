from fastapi import APIRouter, Depends
from typing import List, Dict, Any
from backend.config.db import db
from backend.routes.auth import get_current_user
from backend.models.user import UserInDB
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/summary")
async def get_dashboard_summary(current_user: UserInDB = Depends(get_current_user)):
    try:
        # Get counts from collections
        active_risks_count = await db.get_collection("risks").count_documents({"status": {"$ne": "resolved"}})
        social_count = await db.get_collection("social_mentions").count_documents({})
        partner_count = await db.get_collection("partner_alignments").count_documents({})
        
        # Attempt to extract top keywords from social mentions
        # Using a basic aggregation to split content by space and count words
        try:
            pipeline = [
                {"$project": {"words": {"$split": ["$content", " "]}}},
                {"$unwind": "$words"},
                # Simple filter for length to avoid common stopwords
                {"$match": {"$expr": {"$gt": [{"$strLenCP": "$words"}, 4]}}},
                {"$group": {"_id": "$words", "count": {"$sum": 1}}},
                {"$sort": {"count": -1}},
                {"$limit": 5}
            ]
            
            keywords_cursor = db.get_collection("social_mentions").aggregate(pipeline)
            top_keywords_data = await keywords_cursor.to_list(length=5)
            top_keywords = [item["_id"] for item in top_keywords_data]
            
            if not top_keywords:
                 top_keywords = ["No Data", "Available"]
                 
        except Exception:
            # Fallback to defaults if aggregation fails
            top_keywords = ["Artificial Intelligence", "Market Growth", "Compliance", "Partnership"]
        
        return {
            "social_mentions": social_count,
            "active_risks": active_risks_count,
            "partner_alignments": partner_count,
            "top_keywords": top_keywords
        }
    except Exception as e:
        # Return a safe default instead of 500ing to allow the dashboard to load partially
        print(f"Error loading dashboard summary: {str(e)}")
        return {
            "social_mentions": 0,
            "active_risks": 0,
            "partner_alignments": 0,
            "top_keywords": ["Error Loading Data"]
        }

@router.get("/trends")
async def get_dashboard_trends(current_user: UserInDB = Depends(get_current_user)):
    try:
        collection = db.get_collection("social_mentions")
        
        # Calculate date range for the last 30 days
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=30)
        
        # Aggregation pipeline to group mentions by date
        pipeline = [
            {
                "$match": {
                    "timestamp": {"$gte": start_date, "$lte": end_date}
                }
            },
            {
                "$project": {
                    "date": {"$dateToString": {"format": "%Y-%m-%d", "date": "$timestamp"}},
                    "sentiment_score": {
                        "$switch": {
                            "branches": [
                                {"case": {"$eq": ["$sentiment", "positive"]}, "then": 1.0},
                                {"case": {"$eq": ["$sentiment", "neutral"]}, "then": 0.5},
                                {"case": {"$eq": ["$sentiment", "negative"]}, "then": 0.0}
                            ],
                            "default": 0.5
                        }
                    }
                }
            },
            {
                "$group": {
                    "_id": "$date",
                    "volume": {"$sum": 1},
                    "avg_sentiment": {"$avg": "$sentiment_score"}
                }
            },
            {
                "$sort": {"_id": 1}
            }
        ]
        
        results = await collection.aggregate(pipeline).to_list(length=None)
        
        # Transform results into a map for easy lookup
        data_map = {r["_id"]: r for r in results}
        
        trends = []
        
        # Fill in the last 30 days, using 0 values for missing days
        for i in range(30):
            # Calculate date going from past to present
            d = end_date - timedelta(days=29-i)
            d_str = d.strftime("%Y-%m-%d")
            
            if d_str in data_map:
                trends.append({
                    "date": d_str,
                    "sentiment": round(data_map[d_str]["avg_sentiment"], 2),
                    "volume": data_map[d_str]["volume"]
                })
            else:
                trends.append({
                    "date": d_str,
                    "sentiment": 0.5, # Default neutral sentiment
                    "volume": 0
                })
                
        return trends
    except Exception as e:
        print(f"Error loading dashboard trends: {str(e)}")
        # Return empty trends list instead of 500 error
        return []