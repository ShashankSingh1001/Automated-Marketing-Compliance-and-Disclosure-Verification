from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Offer
from app.schemas import OfferOut, OfferCreate, OfferUpdate

router = APIRouter(prefix="/offers", tags=["offers"])


@router.get("", response_model=list[OfferOut])
def list_offers(db: Session = Depends(get_db)):
    return db.query(Offer).all()


@router.get("/{offer_id}", response_model=OfferOut)
def get_offer(offer_id: str, db: Session = Depends(get_db)):
    offer = db.query(Offer).filter(Offer.offer_id == offer_id).first()
    if offer is None:
        raise HTTPException(status_code=404, detail=f"Offer '{offer_id}' not found")
    return offer


@router.post("", response_model=OfferOut, status_code=201)
def create_offer(payload: OfferCreate, db: Session = Depends(get_db)):
    existing = db.query(Offer).filter(Offer.offer_id == payload.offer_id).first()
    if existing is not None:
        raise HTTPException(status_code=400, detail=f"Offer '{payload.offer_id}' already exists")

    offer = Offer(**payload.model_dump())
    db.add(offer)
    db.commit()
    db.refresh(offer)
    return offer


@router.put("/{offer_id}", response_model=OfferOut)
def update_offer(offer_id: str, payload: OfferUpdate, db: Session = Depends(get_db)):
    offer = db.query(Offer).filter(Offer.offer_id == offer_id).first()
    if offer is None:
        raise HTTPException(status_code=404, detail=f"Offer '{offer_id}' not found")

    # Only apply fields the caller actually provided.
    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(offer, field, value)

    db.commit()
    db.refresh(offer)
    return offer