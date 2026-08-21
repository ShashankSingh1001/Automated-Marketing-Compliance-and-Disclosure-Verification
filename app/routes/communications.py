from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Customer, Offer, Communication
from app.schemas import CommunicationOut, CommunicationGenerateRequest, ComplianceResult
from app.services.communication_service import generate_communication, offer_to_dict, communication_to_dict
from app.services.compliance_service import validate_communication

router = APIRouter(prefix="/communications", tags=["communications"])


@router.get("/{communication_id}", response_model=CommunicationOut)
def get_communication(communication_id: str, db: Session = Depends(get_db)):
    communication = db.query(Communication).filter(
        Communication.communication_id == communication_id
    ).first()
    if communication is None:
        raise HTTPException(status_code=404, detail=f"Communication '{communication_id}' not found")
    return communication


@router.post("/generate", response_model=CommunicationOut, status_code=201)
def generate(payload: CommunicationGenerateRequest, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == payload.customer_id).first()
    if customer is None:
        raise HTTPException(status_code=404, detail=f"Customer '{payload.customer_id}' not found")

    offer = db.query(Offer).filter(Offer.offer_id == payload.offer_id).first()
    if offer is None:
        raise HTTPException(status_code=404, detail=f"Offer '{payload.offer_id}' not found")

    communication = generate_communication(db, customer, offer)
    return communication


@router.post("/validate", response_model=ComplianceResult)
def validate(payload: CommunicationGenerateRequest, db: Session = Depends(get_db)):
    """
    Validates the most recent communication generated for a given
    customer/offer pair against the offer it was generated from.
    """
    offer = db.query(Offer).filter(Offer.offer_id == payload.offer_id).first()
    if offer is None:
        raise HTTPException(status_code=404, detail=f"Offer '{payload.offer_id}' not found")

    communication = (
        db.query(Communication)
        .filter(
            Communication.customer_id == payload.customer_id,
            Communication.offer_id == payload.offer_id,
        )
        .order_by(Communication.communication_id.desc())
        .first()
    )
    if communication is None:
        raise HTTPException(
            status_code=404,
            detail="No communication found for this customer/offer pair; generate one first",
        )

    result = validate_communication(offer_to_dict(offer), communication_to_dict(communication))
    return result