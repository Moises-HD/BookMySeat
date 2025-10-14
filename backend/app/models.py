# app/models.py
from datetime import datetime
from typing import Optional, List
from pydantic import EmailStr
from sqlmodel import SQLModel, Field, Relationship

# -------- Users --------
class UserBase(SQLModel):
    email: EmailStr
    full_name: Optional[str] = None
    is_active: bool = True
    is_staff: bool = False

class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int

# -------- Events --------
class EventBase(SQLModel):
    title: str
    description: Optional[str] = None
    starts_at: datetime
    ends_at: datetime
    venue: Optional[str] = None
    capacity: Optional[int] = None
    price: Optional[float] = None
    is_published: bool = True

class Event(EventBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tickets: List["Ticket"] = Relationship(back_populates="event")

class EventCreate(EventBase):
    pass

class EventUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    starts_at: Optional[datetime] = None
    ends_at: Optional[datetime] = None
    venue: Optional[str] = None
    capacity: Optional[int] = None
    price: Optional[float] = None
    is_published: Optional[bool] = None

class EventRead(EventBase):
    id: int

# -------- Tickets --------
class Ticket(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    event_id: int = Field(foreign_key="event.id")
    user_id: int = Field(foreign_key="user.id")
    purchased_at: datetime = Field(default_factory=datetime.utcnow)
    status: str = "reserved"

    event: Optional[Event] = Relationship(back_populates="tickets")
    user: Optional[User] = Relationship()
