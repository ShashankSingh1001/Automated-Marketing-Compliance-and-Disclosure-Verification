from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict


class CustomerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    customer_id: str
    name: str
    segment: str
    region: str
    credit_score: int


class OfferBase(BaseModel):
    product_type: str
    apr: Optional[float] = None
    fee: Optional[float] = None
    disclaimer_id: Optional[str] = None
    version: int = 1
    status: str = "DRAFT"
    expiry_date: Optional[date] = None


class OfferCreate(OfferBase):
    offer_id: str


class OfferUpdate(BaseModel):
    apr: Optional[float] = None
    fee: Optional[float] = None
    disclaimer_id: Optional[str] = None
    version: Optional[int] = None
    status: Optional[str] = None
    expiry_date: Optional[date] = None


class OfferOut(OfferBase):
    model_config = ConfigDict(from_attributes=True)

    offer_id: str


class CommunicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    communication_id: str
    customer_id: str
    offer_id: str
    offer_version: int
    rendered_apr: Optional[float] = None
    disclosure_id: Optional[str] = None
    status: str


class CommunicationGenerateRequest(BaseModel):
    customer_id: str
    offer_id: str


class ComplianceResult(BaseModel):
    """Result of running compliance validation against an offer/communication."""

    is_compliant: bool
    product_type: str
    failures: list[str] = []