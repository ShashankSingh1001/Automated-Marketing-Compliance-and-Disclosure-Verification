import uuid

from sqlalchemy.orm import Session

from app.models import Customer, Offer, Communication


def offer_to_dict(offer: Offer) -> dict:
    # Converts an Offer ORM row into a plain dict for the compliance service.
    return {
        "offer_id": offer.offer_id,
        "product_type": offer.product_type,
        "apr": float(offer.apr) if offer.apr is not None else None,
        "fee": float(offer.fee) if offer.fee is not None else None,
        "disclaimer_id": offer.disclaimer_id,
        "version": offer.version,
        "status": offer.status,
        "expiry_date": offer.expiry_date,
    }


def communication_to_dict(communication: Communication) -> dict:
    # Converts a Communication ORM row into a plain dict for the compliance service.
    return {
        "communication_id": communication.communication_id,
        "customer_id": communication.customer_id,
        "offer_id": communication.offer_id,
        "offer_version": communication.offer_version,
        "rendered_apr": float(communication.rendered_apr) if communication.rendered_apr is not None else None,
        "disclosure_id": communication.disclosure_id,
        "status": communication.status,
    }


def generate_communication(db: Session, customer: Customer, offer: Offer) -> Communication:
    """
    Builds and persists a Communication record from a customer and an offer.
    Status starts as PENDING; compliance validation happens separately
    via POST /communications/validate or POST /compliance/validate.
    """
    communication = Communication(
        communication_id=str(uuid.uuid4()),
        customer_id=customer.customer_id,
        offer_id=offer.offer_id,
        offer_version=offer.version,
        rendered_apr=offer.apr,
        disclosure_id=offer.disclaimer_id,
        status="PENDING",
    )
    db.add(communication)
    db.commit()
    db.refresh(communication)
    return communication