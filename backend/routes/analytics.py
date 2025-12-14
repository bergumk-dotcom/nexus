from fastapi import APIRouter, Query, HTTPException
from typing import List, Optional
from datetime import datetime, timedelta
import random

router = APIRouter()

# --- Mock Data Helpers ---

def get_random_trend(days=30, base_value=100, variance=10):
    data = []
    current = base_value
    now = datetime.utcnow()
    for i in range(days):
        date = (now - timedelta(days=days-1-i)).strftime("%Y-%m-%d")
        change = random.uniform(-variance, variance)
        current += change
        current = max(0, current) # Ensure positive
        data.append({
            "date": date,
            "value": round(current, 2),
            "change_percent": round((change / (current - change)) * 100, 2) if current - change != 0 else 0
        })
    return data

# --- Endpoints ---

@router.get("/analytics/trends/{metric}")
async def get_historical_trends(
    metric: str,
    period: str = Query("month"),
    comparison: str = Query("mom")
):
    """
    Get historical trends for a specific metric.
    """
    # Mock data generation
    days = 30
    if period == "week":
        days = 7
    elif period == "quarter":
        days = 90
    elif period == "year":
        days = 365
    
    data = get_random_trend(days=days, base_value=500 if metric == "mentions" else 75)
    
    current_value = data[-1]["value"]
    previous_value = data[0]["value"] # Simple comparison
    
    return {
        "metric": metric,
        "period": period,
        "comparison": comparison,
        "data": data,
        "summary": {
            "current": current_value,
            "previous": previous_value,
            "change_percent": round(((current_value - previous_value) / previous_value) * 100, 2) if previous_value != 0 else 0,
            "trend": "up" if current_value > previous_value else "down"
        }
    }

@router.get("/analytics/sentiment-breakdown")
async def get_sentiment_breakdown(period: str = Query("month")):
    """
    Get sentiment breakdown (positive, negative, neutral).
    """
    total = 1250
    positive = int(total * 0.45)
    negative = int(total * 0.15)
    neutral = total - positive - negative
    
    return {
        "period": period,
        "data": [
            {
                "sentiment": "positive",
                "count": positive,
                "percentage": 45.0,
                "change_from_previous": 2.5
            },
            {
                "sentiment": "neutral",
                "count": neutral,
                "percentage": 40.0,
                "change_from_previous": -1.2
            },
            {
                "sentiment": "negative",
                "count": negative,
                "percentage": 15.0,
                "change_from_previous": -0.5
            }
        ],
        "total": total
    }

@router.get("/analytics/risk-heatmap")
async def get_risk_heatmap(period: str = Query("month")):
    """
    Get risk heatmap data.
    """
    categories = ["Operational", "Financial", "Compliance", "Strategic", "Reputational"]
    severities = ["low", "medium", "high", "critical"]
    
    data = []
    total_risks = 0
    
    for category in categories:
        for severity in severities:
            count = random.randint(0, 15)
            # Make critical less likely
            if severity == "critical":
                count = random.randint(0, 3)
            
            if count > 0:
                total_risks += count
                data.append({
                    "category": category,
                    "severity": severity,
                    "count": count,
                    "percentage": 0 # Calculator later or ignore for mock
                })
    
    # Update percentages
    for item in data:
        item["percentage"] = round((item["count"] / total_risks) * 100, 1)

    return {
        "data": data,
        "total_risks": total_risks,
        "period": period
    }

@router.get("/analytics/partner-rankings")
async def get_partner_rankings(period: str = Query("month")):
    """
    Get partner rankings based on scores.
    """
    partners = [
        "TechCorp Solutions", "InnovateX", "Global Systems Inc", 
        "Alpha Dynamics", "FutureVision AI"
    ]
    
    rankings = []
    for i, name in enumerate(partners):
        score = random.randint(70, 98)
        rankings.append({
            "partner_id": f"p-{i+1}",
            "partner_name": name,
            "score": score,
            "rank": 0, # To be sorted
            "metrics": {
                "alignment_score": random.randint(70, 99),
                "sentiment_score": random.randint(60, 95),
                "mention_count": random.randint(100, 5000),
                "risk_count": random.randint(0, 5)
            },
            "change_from_previous": random.choice([-2, -1, 0, 1, 2, 3])
        })
    
    # Sort by score descending
    rankings.sort(key=lambda x: x["score"], reverse=True)
    
    # Assign ranks
    for i, item in enumerate(rankings):
        item["rank"] = i + 1
        
    return {
        "period": period,
        "rankings": rankings,
        "total": len(rankings)
    }

@router.get("/analytics/investment-pipeline")
async def get_investment_pipeline(period: str = Query("month")):
    """
    Get investment pipeline funnel data.
    """
    stages = [
        {"stage": "Screening", "count": 120, "value": 5000000, "conversion_rate": 100},
        {"stage": "Due Diligence", "count": 45, "value": 12000000, "conversion_rate": 37.5},
        {"stage": "Negotiation", "count": 12, "value": 8500000, "conversion_rate": 26.6},
        {"stage": "Closed", "count": 5, "value": 3200000, "conversion_rate": 41.6}
    ]
    
    total_opportunities = sum(s["count"] for s in stages)
    total_value = sum(s["value"] for s in stages)
    
    return {
        "stages": stages,
        "total_opportunities": total_opportunities,
        "total_value": total_value,
        "period": period
    }

@router.get("/analytics/summary")
async def get_analytics_summary():
    """
    Get analytics dashboard summary.
    """
    return {
        "overview": {
            "total_mentions": 15420,
            "total_risks": 23,
            "total_partners": 12,
            "total_investments": 5,
            "active_alerts": 3
        },
        "trends": {
            "mentions_trend": 12.5,
            "sentiment_trend": 5.2,
            "risk_trend": -2.1,
            "investment_trend": 8.4
        },
        "top_keywords": [
            {"keyword": "Generative AI", "count": 450, "sentiment": 0.8},
            {"keyword": "Supply Chain", "count": 320, "sentiment": -0.2},
            {"keyword": "Sustainability", "count": 280, "sentiment": 0.6},
            {"keyword": "Cloud Native", "count": 210, "sentiment": 0.4},
            {"keyword": "Cybersecurity", "count": 190, "sentiment": 0.1}
        ],
        "recent_activity": [
            {
                "type": "alert",
                "description": "New high risk detected in Supply Chain",
                "timestamp": (datetime.utcnow() - timedelta(minutes=15)).isoformat()
            },
            {
                "type": "investment",
                "description": "TechCorp Solutions moved to Due Diligence",
                "timestamp": (datetime.utcnow() - timedelta(hours=2)).isoformat()
            },
            {
                "type": "report",
                "description": "Monthly Performance Report generated",
                "timestamp": (datetime.utcnow() - timedelta(hours=5)).isoformat()
            }
        ]
    }