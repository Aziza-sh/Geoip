import uuid
from sqlalchemy import Column, String, Boolean, Index, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from .db import Base


class GeoIPRecord(Base):
    __tablename__ = "geoip"

    row_id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    client_ip = Column(String, nullable=False, index=True)
    client_position = Column(String, nullable=True)
    continent = Column(String, nullable=True)
    continent_code = Column(String, nullable=True)
    country = Column(String, nullable=True)
    country_code = Column(String, nullable=True)
    region = Column(String, nullable=True)
    region_name = Column(String, nullable=True)
    city = Column(String, nullable=True)
    org = Column(String, nullable=True)
    mobile = Column(Boolean, nullable=True)
    asname = Column(String, nullable=True)
    user_id = Column(PG_UUID(as_uuid=True), nullable=False, index=True)
    error = Column(Boolean, nullable=True, index=True)
    processing = Column(Boolean, nullable=False, default=False, index=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(
        TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    __table_args__ = (
        Index("ix_geoip_pending", "client_position", "error", "processing"),
    )
