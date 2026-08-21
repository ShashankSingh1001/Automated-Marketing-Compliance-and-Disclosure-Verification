from datetime import date, timedelta
from app.services.compliance_service import validate_offer, validate_communication

today = date.today()

valid_cc = dict(offer_id='CC001', product_type='CREDIT_CARD', apr=19.9, fee=999,
                disclaimer_id='DISC_CC_01', version=2, status='APPROVED',
                expiry_date=today + timedelta(days=30))

print("Valid offer:", validate_offer(valid_cc, today=today))
print("Missing disclosure:", validate_offer(dict(valid_cc, disclaimer_id=None), today=today))
print("Negative APR:", validate_offer(dict(valid_cc, apr=-5), today=today))
print("Expired:", validate_offer(dict(valid_cc, expiry_date=today - timedelta(days=1)), today=today))