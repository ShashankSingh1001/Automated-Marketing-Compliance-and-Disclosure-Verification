from datetime import date, timedelta

from app.database import SessionLocal, init_db
from app.models import Customer, Offer, Disclosure


def seed_customers(db):
    customers = [
        Customer(
            customer_id="CUST001",
            name="Rahul",
            segment="PREMIUM",
            region="IN",
            credit_score=780,
        ),
        Customer(
            customer_id="CUST002",
            name="Priya",
            segment="STANDARD",
            region="IN",
            credit_score=690,
        ),
        Customer(
            customer_id="CUST003",
            name="Amit",
            segment="STANDARD",
            region="IN",
            credit_score=610,
        ),
    ]
    db.add_all(customers)


def seed_disclosures(db):
    disclosures = [
        Disclosure(
            disclosure_id="DISC_CC_01",
            product_type="CREDIT_CARD",
            text=(
                "This offer is subject to credit approval. APR and fees are "
                "accurate as of the offer date and may vary based on "
                "creditworthiness. Terms and conditions apply."
            ),
            version=1,
            active=True,
        ),
        Disclosure(
            disclosure_id="DISC_PL_01",
            product_type="PERSONAL_LOAN",
            text=(
                "Loan approval is subject to eligibility criteria. Interest "
                "rate and processing fee shown are indicative and may change "
                "based on final underwriting."
            ),
            version=1,
            active=True,
        ),
    ]
    db.add_all(disclosures)


def seed_offers(db):
    today = date.today()
    offers = [
        Offer(
            offer_id="CC001",
            product_type="CREDIT_CARD",
            apr=19.9,
            fee=999,
            disclaimer_id="DISC_CC_01",
            version=2,
            status="APPROVED",
            expiry_date=today + timedelta(days=90),
        ),
        Offer(
            offer_id="CC002",
            product_type="CREDIT_CARD",
            apr=22.5,
            fee=499,
            disclaimer_id="DISC_CC_01",
            version=1,
            status="DRAFT",
            expiry_date=today + timedelta(days=30),
        ),
        Offer(
            offer_id="PL001",
            product_type="PERSONAL_LOAN",
            apr=13.5,
            fee=1500,
            disclaimer_id="DISC_PL_01",
            version=1,
            status="APPROVED",
            expiry_date=today + timedelta(days=60),
        ),
    ]
    db.add_all(offers)


def seed_all():
    init_db()
    db = SessionLocal()
    try:
        # Avoid duplicate inserts if the DB has already been seeded.
        if db.query(Customer).count() > 0:
            print("Database already contains data. Skipping seed.")
            return

        seed_customers(db)
        seed_disclosures(db)
        seed_offers(db)
        db.commit()
        print("Seed data inserted successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    seed_all()