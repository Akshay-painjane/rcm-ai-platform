from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    JWT_ALGORITHM: str = "RS256"
    JWT_PRIVATE_KEY: str
    JWT_PUBLIC_KEY: str

    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str

    class Config:
        env_file = ".env"

settings = Settings()
