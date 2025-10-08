@router.post("/orders/{event_id}/checkout")
@limiter.limit("3/minute")
def checkout(event_id: int, qty: int = 1, user=Depends(current_user), s: Session = Depends(get_session)):
    # 1) crear Order -> status paid (mock); 2) generar tickets + PNG; 3) subir a S3; 4) email async
    order = Order(user_id=user.id, event_id=event_id, qty=qty, status="paid")
    s.add(order); s.commit(); s.refresh(order)
    tickets = []
    for i in range(qty):
        serial = f"{event_id}-{order.id}-{i+1}-{secrets.token_hex(4)}"
        png = make_qr_png(make_payload(serial))
        key = f"qr/{serial}.png"
        s3_put_bytes(key, png, content_type="image/png")
        t = Ticket(order_id=order.id, event_id=event_id, serial=serial, qr_s3_key=key)
        s.add(t); tickets.append(t)
    s.commit()
    send_order_email.delay(order.id) # Celery
    return {"order_id": order.id, "tickets": [{"serial": t.serial, "qr_key": t.qr_s3_key} for t in tickets]}