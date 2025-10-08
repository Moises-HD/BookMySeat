class Ticket(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    order_id: int
    event_id: int
    serial: str # único
    qr_s3_key: str | None = None
    validated_at: datetime | None = None