from pydantic import BaseModel
from datetime import date
from enum import Enum


class RecordType(str, Enum):
    income = "income"
    expense = "expense"


class RecordCreate(BaseModel):
    amount: float
    type: RecordType
    category: str
    date: date
    notes: str


class RecordResponse(BaseModel):
    id: int
    amount: float
    type: RecordType
    category: str
    date: date
    notes: str

    class Config:
        from_attributes = True


class SummaryResponse(BaseModel):
    total_income: float
    total_expense: float
    balance: float