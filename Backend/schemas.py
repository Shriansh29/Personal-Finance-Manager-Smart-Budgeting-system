from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class Expense(BaseModel):
    amount: float
    category: str
    description: Optional[str] = ""
    date: datetime

class Budget(BaseModel):
    category: str
    month: str        # YYYY-MM
    amount: int
