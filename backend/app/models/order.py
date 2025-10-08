class Order(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int
    event_id: int
    qty: int = 1
    status: Literal["pending","paid","expired","refunded"] = "pending"