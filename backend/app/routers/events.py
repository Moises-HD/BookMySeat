from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.db import get_session
from app.models import Event, EventCreate, EventRead, EventUpdate

router = APIRouter()

@router.get("/events", response_model=List[EventRead])
def list_events(session: Session = Depends(get_session)):
    return session.exec(select(Event).order_by(Event.id)).all()

@router.post("/events", response_model=EventRead, status_code=201)
def create_event(payload: EventCreate, session: Session = Depends(get_session)):
    ev = Event.model_validate(payload)
    session.add(ev)
    session.commit()
    session.refresh(ev)
    return ev

@router.get("/events/{event_id}", response_model=EventRead)
def get_event(event_id: int, session: Session = Depends(get_session)):
    ev = session.get(Event, event_id)
    if not ev:
        raise HTTPException(status_code=404, detail="Not found")
    return ev

@router.patch("/events/{event_id}", response_model=EventRead)
def update_event(event_id: int, payload: EventUpdate, session: Session = Depends(get_session)):
    ev = session.get(Event, event_id)
    if not ev:
        raise HTTPException(status_code=404, detail="Not found")
    updates = payload.model_dump(exclude_unset=True)
    for k, v in updates.items():
        setattr(ev, k, v)
    session.add(ev)
    session.commit()
    session.refresh(ev)
    return ev

@router.delete("/events/{event_id}", status_code=204)
def delete_event(event_id: int, session: Session = Depends(get_session)):
    ev = session.get(Event, event_id)
    if not ev:
        raise HTTPException(status_code=404, detail="Not found")
    session.delete(ev)
    session.commit()
    return