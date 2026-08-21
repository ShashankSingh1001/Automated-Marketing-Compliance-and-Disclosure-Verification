COMPLIANCE_RULES = {
    "CREDIT_CARD": {
        "required_fields": ["apr", "annual_fee", "disclaimer"],
        "required_disclosure": "DISC_CC_01",
    },
    "PERSONAL_LOAN": {
        "required_fields": ["interest_rate", "processing_fee", "disclaimer"],
        "required_disclosure": "DISC_PL_01",
    },
}


def get_rules_for_product(product_type: str) -> dict:
    return COMPLIANCE_RULES[product_type]