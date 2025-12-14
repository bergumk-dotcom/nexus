from pydantic import BaseModel, Field, BeforeValidator
from typing import Optional, Annotated
from datetime import datetime

PyObjectId = Annotated[str, BeforeValidator(str)]

class MarketTrend(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    category: str
    value: float
    change: float
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    model_config = {
        "populate_by_name": True,
        "json_encoders": {datetime: lambda v: v.isoformat()}
    }

class CompetitorActivity(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    name: str
    action: str
    impact: str
    date: str  # Using string for simplified date handling as per likely frontend expectation or ISO format
    
    model_config = {
        "populate_by_name": True,
    }