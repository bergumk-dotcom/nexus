from pydantic import BaseModel, Field, BeforeValidator
from typing import Optional, Annotated
from datetime import datetime

PyObjectId = Annotated[str, BeforeValidator(str)]

class AIInvestment(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    technology: str
    investment_amount: float
    roi: float
    maturity_level: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    model_config = {
        "populate_by_name": True,
        "json_encoders": {datetime: lambda v: v.isoformat()}
    }