from fastapi import APIRouter, HTTPException, Query, Path, WebSocket, WebSocketDisconnect
from typing import List, Optional
from backend.config.db import db
from backend.utils.websocket_manager import manager
from backend.models.notification import Notification, NotificationList, UnreadCount
from datetime import datetime, timedelta
from bson import ObjectId

router = APIRouter()

@router.websocket("/ws/notifications")
async def websocket_endpoint(websocket: WebSocket, token: Optional[str] = Query(None)):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        manager.disconnect(websocket)

@router.get("/notifications", response_model=NotificationList)
async def get_notifications(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=100),
    unread_only: bool = False
):
    try:
        collection = db.get_collection("notifications")
        
        # Seed if empty
        if await collection.count_documents({}) == 0:
            await seed_notifications(collection)
        
        query = {}
        if unread_only:
            query["read_at"] = None
            
        total = await collection.count_documents(query)
        
        cursor = collection.find(query).sort("created_at", -1).skip((page - 1) * page_size).limit(page_size)
        items = await cursor.to_list(length=page_size)
        
        return {
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
            "has_more": (page * page_size) < total
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/notifications/unread-count", response_model=UnreadCount)
async def get_unread_count():
    try:
        collection = db.get_collection("notifications")
        
        # Seed if empty (to ensure consistent experience)
        if await collection.count_documents({}) == 0:
            await seed_notifications(collection)

        count = await collection.count_documents({"read_at": None})
        return {"count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.patch("/notifications/{id}/read", response_model=Notification)
async def mark_as_read(id: str = Path(..., title="The ID of the notification")):
    try:
        collection = db.get_collection("notifications")
        
        update_result = await collection.find_one_and_update(
            {"_id": ObjectId(id)},
            {"$set": {"read_at": datetime.utcnow()}},
            return_document=True
        )
        
        if not update_result:
            raise HTTPException(status_code=404, detail="Notification not found")
            
        return update_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/notifications/mark-all-read")
async def mark_all_as_read():
    try:
        collection = db.get_collection("notifications")
        result = await collection.update_many(
            {"read_at": None},
            {"$set": {"read_at": datetime.utcnow()}}
        )
        return {"message": f"Marked {result.modified_count} notifications as read"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/notifications/{id}")
async def delete_notification(id: str):
    try:
        collection = db.get_collection("notifications")
        result = await collection.delete_one({"_id": ObjectId(id)})
        
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Notification not found")
            
        return {"message": "Notification deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def seed_notifications(collection):
    notifications = [
        {
            "type": "risk_alert",
            "title": "New High Risk Identified",
            "body": "A new high severity risk 'GDPR Compliance Breach' has been reported.",
            "severity": "critical",
            "created_at": datetime.utcnow() - timedelta(minutes=5),
            "read_at": None
        },
        {
            "type": "partner_update",
            "title": "Partner Score Update",
            "body": "TechCorp's alignment score has increased by 5%.",
            "severity": "info",
            "created_at": datetime.utcnow() - timedelta(hours=2),
            "read_at": None
        },
        {
            "type": "investment_opportunity",
            "title": "New AI Investment Opportunity",
            "body": "Analysis suggests high ROI potential in Generative AI sector.",
            "severity": "info",
            "created_at": datetime.utcnow() - timedelta(days=1),
            "read_at": datetime.utcnow() - timedelta(hours=10)
        },
        {
            "type": "system_alert",
            "title": "Scheduled Maintenance",
            "body": "System will be down for maintenance on Sunday at 2 AM UTC.",
            "severity": "warning",
            "created_at": datetime.utcnow() - timedelta(days=2),
            "read_at": datetime.utcnow() - timedelta(days=1)
        }
    ]
    await collection.insert_many(notifications)