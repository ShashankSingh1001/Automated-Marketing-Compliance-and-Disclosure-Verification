from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Offer
from app.schemas import ComplianceResult
from app.services.communication_service import offer_to_dict
from app.services.compliance_service import validate_offer
from app.services.compliance_rules import get_rules_for_product

router = APIRouter(prefix="/compliance", tags=["compliance"])


class ComplianceValidateRequest(BaseModel):
    offer_id: str


@router.post("/validate", response_model=ComplianceResult)
def validate(payload: ComplianceValidateRequest, db: Session = Depends(get_db)):
    offer = db.query(Offer).filter(Offer.offer_id == payload.offer_id).first()
    if offer is None:
        raise HTTPException(status_code=404, detail=f"Offer '{payload.offer_id}' not found")

    result = validate_offer(offer_to_dict(offer))
    return result


@router.get("/rules/{product_type}")
def get_rules(product_type: str):
    try:
        return get_rules_for_product(product_type)
    except KeyError:
        raise HTTPException(status_code=404, detail=f"No compliance rules for product type '{product_type}'")