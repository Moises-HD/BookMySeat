from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    jwt_secret: str
    jwt_algo: str = "HS256"
    access_token_min: int = 15
    refresh_token_days: int = 7
    redis_url: str
    s3_endpoint: str
    s3_region: str
    s3_bucket: str
    s3_access_key: str
    s3_secret_key: str
    s3_secure: bool = False
    hmac_secret: str
    password_scheme: str = "argon2"
    class Config:
        env_file = ".env"


settings = Settings()