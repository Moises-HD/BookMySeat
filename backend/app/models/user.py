class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: EmailStr
    hashed_password: str
    is_active: bool = True
    is_admin: bool = False
    totp_secret: str | None = None