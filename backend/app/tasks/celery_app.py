from celery import Celery
from app.config import settings


app = Celery("bookmyseat", broker=settings.redis_url, backend=settings.redis_url)
app.conf.timezone = "Europe/Madrid"


@app.task
def send_order_email(order_id: int):
    # buscar order + tickets y enviar email (SMTP o servicio externo)
    ...


@app.on_after_configure.connect
def setup_periodic(sender, **kwargs):
    sender.add_periodic_task(60.0, expire_pending_orders.s(), name="expire pending")


@app.task
def expire_pending_orders():
    # set status="expired" a orders pendientes antiguas y liberar asientos
    ...