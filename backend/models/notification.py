from pydantic import BaseModel, Field, BeforeValidator
from typing import Optional, Annotated
from datetime import datetime
from enum import Enum

PyObjectId = Annotated[str, BeforeValidator(str)]

class NotificationType(str, Enum):
    RISK_ALERT = "risk_alert"
    PARTNER_UPDATE = "partner_update"
    INVESTMENT_OPPORTUNITY = "investment_opportunity"
    SYSTEM_ALERT = "system_alert"

class NotificationSeverity(str, Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"

class Notification(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    type: NotificationType
    title: str
    body: str
    severity: NotificationSeverity
    read_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = {
        "populate_by_name": True,
        "json_encoders": {datetime: lambda v: v.isoformat()}
    }

class NotificationList(BaseModel):
    items: list[Notification]
    total: int
    page: int
    page_size: int
    has_more: bool

class UnreadCount(BaseModel):
    count: int