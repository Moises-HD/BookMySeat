import hmac, hashlib, qrcode, io
from base64 import urlsafe_b64encode
from app.config import settings


def sign_ticket(serial: str) -> str:
    mac = hmac.new(settings.hmac_secret.encode(), serial.encode(), hashlib.sha256).digest()
    return urlsafe_b64encode(mac).decode()


def make_payload(serial: str) -> dict:
    return {"s": serial, "sig": sign_ticket(serial)}


def make_qr_png(data: dict) -> bytes:
    qr = qrcode.QRCode(version=1, box_size=8, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buf = io.BytesIO(); img.save(buf, format="PNG"); return buf.getvalue()