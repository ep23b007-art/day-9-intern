from pydantic import BaseModel
from typing import Optional


class TripSlots(BaseModel):
    source: Optional[str] = None
    destination: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    travelers: Optional[int] = None
    budget: Optional[int] = None
    trip_type: Optional[str] = None