from pydantic import BaseModel
from typing import Optional
from uuid import UUID


class GeoIPResponse(BaseModel):
    row_id: UUID
    client_ip: str
    client_position: Optional[str] = None
    continent: Optional[str] = None
    continent_code: Optional[str] = None
    country: Optional[str] = None
    country_code: Optional[str] = None
    region: Optional[str] = None
    region_name: Optional[str] = None
    city: Optional[str] = None
    org: Optional[str] = None
    mobile: Optional[bool] = None
    asname: Optional[str] = None
    user_id: UUID
    error: Optional[bool] = None
    processing: bool = False

    class Config:
        orm_mode = True
