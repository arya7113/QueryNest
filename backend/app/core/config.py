from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    GOOGLE_REDIRECT_URI: str

    BACKEND_URL: str
    FRONTEND_URL: str

    JWT_SECRET_KEY: str

    DATABASE_URL: str

    class Config:
        env_file = ".env"

settings = Settings()