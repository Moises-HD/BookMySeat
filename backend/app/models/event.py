class Event(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    description: str | None = None
    starts_at: datetime
    ends_at: datetime
    venue: str | None = None
    total_seats: int
    available_seats: int
    cover_image_url: str | None = None