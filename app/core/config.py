from pydantic import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME : str = "Order System API"
    DATABASE_URL : str
    JWT_SECRET   : str
    JWT_ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"

settings = Settings()