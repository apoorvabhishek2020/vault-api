from enum import Enum
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4
from pydantic import BaseModel, Field, field_validator

class TransactionType(str, Enum):
    INCOME = "INCOME"
    EXPENSE = "EXPENSE"

class Transaction(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    amount: float = Field(..., description="The transaction amount")
    currency: str = Field(default="USD", min_length=3, max_length=3)
    transaction_type: TransactionType
    description: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)

    @field_validator('amount')
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("Amount must be greater than zero.")
        return v