"""Data models for receipt processing."""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional


class ReceiptItem(BaseModel):
    """Individual line item on a receipt."""
    name: str
    price: float
    quantity: int = 1
    category: Optional[str] = None


class ReceiptData(BaseModel):
    """Extracted receipt information."""
    id: Optional[str] = None
    file_name: str
    merchant: str
    date: datetime
    total: float
    subtotal: Optional[float] = None
    tax: Optional[float] = None
    tip: Optional[float] = None
    items: List[ReceiptItem] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0, default=0.0)
    raw_ocr_text: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ReceiptProcessRequest(BaseModel):
    """Request to process a receipt."""
    account_id: str
    actual_server_url: Optional[str] = None
    actual_password: Optional[str] = None
    budget_id: Optional[str] = None


class ReceiptProcessResponse(BaseModel):
    """Response from receipt processing."""
    transaction_id: Optional[str]
    receipt_data: ReceiptData
    matches: List["MatchResult"]
    status: str  # "matched", "created", "manual_review_needed"
    message: str


class MatchResult(BaseModel):
    """Result of matching a receipt to a transaction."""
    transaction_id: str
    score: float = Field(ge=0.0, le=100.0)
    confidence: float = Field(ge=0.0, le=1.0)
    amount_diff: float = 0.0
    date_diff_days: int = 0
    merchant_similarity: float = Field(ge=0.0, le=100.0)

    class Config:
        json_schema_extra = {
            "example": {
                "transaction_id": "txn_123",
                "score": 95.5,
                "confidence": 0.95,
                "amount_diff": 0.01,
                "date_diff_days": 1,
                "merchant_similarity": 98.0
            }
        }
