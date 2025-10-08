from sqlmodel import SQLModel


class Timestamped(SQLModel, table=False):
    created_at: datetime | None = Field(default_factory=datetime.utcnow)
    updated_at: datetime | None = Field(default_factory=datetime.utcnow)