from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.db import get_session
from app.models import Event, EventCreate, EventRead, EventUpdate, EventBase
from app.routers.auth import get_current_user, User

router = APIRouter()

@router.get("/events", response_model=list[EventRead])
def list_events(session: Session = Depends(get_session)):
    return session.exec(select(Event)).all()

@router.post("/events", response_model=EventRead, status_code=201)
def create_event(
    payload: EventBase,
    session: Session = Depends(get_session),
    current: User = Depends(get_current_user),
):
    if not current.is_admin:
        raise HTTPException(status_code=403, detail="Admins only")
    ev = Event(**payload.model_dump())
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