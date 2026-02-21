import logging
from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from general.db import Base, engine, SessionLocal
from general.models import GeoIPRecord
from general.schemas import GeoIPResponse
from general.settings import settings

logging.basicConfig(level=settings.LOG_LEVEL)
logger = logging.getLogger("backend")

Base.metadata.create_all(bind=engine)

app = FastAPI(title="GeoIP Backend Service")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/user", response_model=List[GeoIPResponse])
def get_user_records(user_id: UUID = Query(...), db: Session = Depends(get_db)):
    records = (
        db.query(GeoIPRecord)
        .filter(
            GeoIPRecord.user_id == user_id,
            (GeoIPRecord.error == None) | (GeoIPRecord.error == False),
        )
        .all()
    )
    return records
