from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.db import get_session
from app.models import Ticket, Event
from app.deps import get_current_user

router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.post("")
def create_ticket(event_id: int, quantity: int, session: Session = Depends(get_session), user=Depends(get_current_user)):
    event = session.exec(select(Event).where(Event.id == event_id)).first()
    if not event or not event.is_published:
        raise HTTPException(404, "Event not found")
    if event.capacity < quantity:
        raise HTTPException(400, "Not enough capacity")
    total = event.price * quantity
    ticket = Ticket(event_id=event.id, user_id=user.id, quantity=quantity, total_price=total)
    event.capacity -= quantity
    session.add(ticket); session.add(event); session.commit(); session.refresh(ticket)
    return ticket

@router.get("/mine")
def my_tickets(session: Session = Depends(get_session), user=Depends(get_current_user)):
    return session.exec(select(Ticket).where(Ticket.user_id == user.id)).all()
