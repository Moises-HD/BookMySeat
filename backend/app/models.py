from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class EventBase(SQLModel):
    title: str
    description: Optional[str] = None
    starts_at: datetime
    ends_at: datetime
    venue: Optional[str] = None
    capacity: int = 0
    price: float = 0.0
    is_published: bool = True

class Event(EventBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

# --- Users ---
class UserBase(SQLModel):
    email: str

class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    password_hash: str
    is_admin: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

# --- Tickets ---
class TicketBase(SQLModel):
    quantity: int

class Ticket(TicketBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    event_id: int = Field(foreign_key="event.id")
    user_id: int = Field(foreign_key="user.id")
    total_price: float
    status: str = "CONFIRMED"
    created_at: datetime = Field(default_factory=datetime.utcnow)
