@router.post("/tickets/validate")
def validate_ticket(payload: dict, s: Session = Depends(get_session)):
    serial = payload.get("s"); sig = payload.get("sig")
    if not serial or not sig: raise HTTPException(400, "bad payload")
    if sig != sign_ticket(serial): raise HTTPException(400, "invalid signature")
    t = s.exec(select(Ticket).where(Ticket.serial==serial)).first()
    if not t: raise HTTPException(404, "not found")
    if t.validated_at: raise HTTPException(409, "already validated")
    t.validated_at = datetime.utcnow(); s.add(t); s.commit();
    return {"ok": True, "ticket": {"serial": t.serial, "validated_at": t.validated_at}}