from datetime import date
from typing import Optional

from app.services.compliance_rules import get_rules_for_product


def check_required_fields(product_type: str, offer: dict) -> list[str]:
    failures = []
    try:
        rules = get_rules_for_product(product_type)
    except KeyError:
        return [f"Unknown product type: {product_type}"]

    # Map spec-level field names to the offer dict's actual column names.
    field_map = {
        "apr": "apr",
        "interest_rate": "apr",
        "annual_fee": "fee",
        "processing_fee": "fee",
        "disclaimer": "disclaimer_id",
    }

    for field in rules["required_fields"]:
        actual_key = field_map.get(field, field)
        value = offer.get(actual_key)
        if value is None:
            failures.append(f"Missing required field: {field}")

    if offer.get("customer_id") is None and "customer_id" in offer:
        failures.append("Missing required field: customer_id")

    if offer.get("offer_id") is None:
        failures.append("Missing required field: offer_id")

    return failures


def check_financial_validity(offer: dict) -> list[str]:
    """APR must be > 0. Fee must be >= 0."""
    failures = []
    apr = offer.get("apr")
    fee = offer.get("fee")

    if apr is None:
        failures.append("APR is missing")
    elif apr <= 0:
        failures.append(f"APR must be greater than 0, got {apr}")

    if fee is None:
        failures.append("Fee is missing")
    elif fee < 0:
        failures.append(f"Fee must be >= 0, got {fee}")

    return failures


def check_offer_status(offer: dict) -> list[str]:
    """Offer status must be APPROVED to be eligible for publishing."""
    status = offer.get("status")
    if status != "APPROVED":
        return [f"Offer status must be APPROVED, got '{status}'"]
    return []


def check_expiry(offer: dict, today: Optional[date] = None) -> list[str]:
    """Offer expiry_date must be on or after today."""
    today = today or date.today()
    expiry_date = offer.get("expiry_date")

    if expiry_date is None:
        return ["Offer has no expiry_date"]
    if expiry_date < today:
        return [f"Offer expired on {expiry_date}"]
    return []


def check_disclosure(product_type: str, offer: dict) -> list[str]:
    """
    The offer's disclaimer_id must match the required disclosure for its
    product type (per compliance_rules.py). Catches both missing and
    mismatched (e.g. wrong-product) disclosures.
    """
    try:
        rules = get_rules_for_product(product_type)
    except KeyError:
        return [f"Unknown product type: {product_type}"]

    required_disclosure = rules["required_disclosure"]
    actual_disclosure = offer.get("disclaimer_id")

    if actual_disclosure is None:
        return [f"Missing disclosure; expected '{required_disclosure}'"]
    if actual_disclosure != required_disclosure:
        return [
            f"Wrong disclosure: expected '{required_disclosure}', "
            f"got '{actual_disclosure}'"
        ]
    return []


def check_version_match(offer_version: int, communication_version: int) -> list[str]:
    """
    The version rendered in a communication must match the latest
    approved offer version.
    """
    if offer_version != communication_version:
        return [
            f"Version mismatch: offer version is {offer_version}, "
            f"communication version is {communication_version}"
        ]
    return []


def validate_offer(offer: dict, today: Optional[date] = None) -> dict:
    """
    Run all offer-level compliance checks and return an aggregated result.

    offer: dict with keys matching the Offer model
        (offer_id, product_type, apr, fee, disclaimer_id, version,
         status, expiry_date)
    """
    product_type = offer.get("product_type")
    failures: list[str] = []

    failures += check_required_fields(product_type, offer)
    failures += check_financial_validity(offer)
    failures += check_offer_status(offer)
    failures += check_expiry(offer, today=today)
    failures += check_disclosure(product_type, offer)

    return {
        "is_compliant": len(failures) == 0,
        "product_type": product_type,
        "failures": failures,
    }


def validate_communication(offer: dict, communication: dict, today: Optional[date] = None) -> dict:
    """
    Run offer-level checks plus version-match check between the offer
    and the generated communication.
    """
    result = validate_offer(offer, today=today)

    version_failures = check_version_match(
        offer_version=offer.get("version"),
        communication_version=communication.get("offer_version"),
    )
    result["failures"] += version_failures
    result["is_compliant"] = len(result["failures"]) == 0

    return result