from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class EventBase(SQLModel):
    title: str
    description: Optional[str] = None
    starts_at: datetime
    ends_at: datetime
    venue: Optional[str] = None
    capacity: Optional[int] = None
    price: Optional[float] = None
    is_published: bool = False

class Event(EventBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

class EventCreate(EventBase):
    pass

class EventRead(EventBase):
    id: int

class EventUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    starts_at: Optional[datetime] = None
    ends_at: Optional[datetime] = None
    venue: Optional[str] = None
    capacity: Optional[int] = None
    price: Optional[float] = None
    is_published: Optional[bool] = None