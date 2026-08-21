from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.routes import customers, offers, communications, compliance


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Ensures tables exist even if seed_data.py was not run first.
    init_db()
    yield


app = FastAPI(title="Automated Marketing Compliance and Disclosure Verification", lifespan=lifespan)

app.include_router(customers.router)
app.include_router(offers.router)
app.include_router(communications.router)
app.include_router(compliance.router)


@app.get("/")
def root():
    return {"status": "ok", "service": "qa-automation"}