import logging
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests
from sqlalchemy import select
from sqlalchemy.orm import Session

from general.db import SessionLocal
from general.models import GeoIPRecord
from general.settings import settings

logging.basicConfig(level=settings.LOG_LEVEL)
logger = logging.getLogger("geoip-worker")

FALLBACK_API_URL = settings.FALLBACK_API_URL
RATE_LIMIT = settings.FALLBACK_RATE_LIMIT
MAX_WORKERS = settings.FALLBACK_MAX_WORKERS


def fetch_and_lock_batch(db: Session, limit: int):
    stmt = (
        select(GeoIPRecord)
        .where(
            GeoIPRecord.client_position == None,
            GeoIPRecord.error == None,
            GeoIPRecord.processing == False,
        )
        .with_for_update(skip_locked=True)
        .limit(limit)
    )
    results = db.execute(stmt).scalars().all()
    for rec in results:
        rec.processing = True
    db.commit()
    return results


def lookup_ip(ip: str, session: requests.Session) -> str | None:
    """Вызов внешнего API ip-api.com"""
    url = FALLBACK_API_URL.format(ip=ip)
    try:
        resp = session.get(url, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        if data.get("status") != "success":
            return None
        city = data.get("city")
        country = data.get("country")
        if city or country:
            return ", ".join(filter(None, [city, country]))
        return None
    except Exception as e:
        logger.debug(f"IP lookup failed {ip}: {e}")
        return None


def process_record(rec: GeoIPRecord, session: requests.Session):
    try:
        position = lookup_ip(rec.client_ip, session)
        if position:
            rec.client_position = position
            rec.error = False
        else:
            rec.error = True
    finally:
        rec.processing = False
        if RATE_LIMIT > 0:
            time.sleep(RATE_LIMIT)


def process_batch():
    with SessionLocal() as db:
        records = fetch_and_lock_batch(db, settings.BATCH_SIZE)
        if not records:
            logger.debug("No records to process")
            return
        with requests.Session() as session:
            with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
                futures = [
                    executor.submit(process_record, rec, session) for rec in records
                ]
                for f in as_completed(futures):
                    _ = f.result()
        db.commit()
        logger.info(f"Processed {len(records)} records")


def main_loop():
    logger.info("Worker started (public IP API only)")
    while True:
        try:
            process_batch()
        except Exception as e:
            logger.exception(f"Worker error: {e}")
        time.sleep(30)


if __name__ == "__main__":
    main_loop()
