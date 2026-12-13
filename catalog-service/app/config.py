from pydantic_settings import BaseSettings
import os
from dotenv import load_dotenv


load_dotenv()

class Setting(BaseSettings):
    POSTGRES_USER: str = os.getenv("POSTGRES_USER")
    POSTGRES_HOST: str = os.getenv("POSTGRES_HOST")
    POSTGRES_PASSWORD: str  = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_DB: str  = os.getenv("POSTGRES_DB")
    PORT: int = os.getenv("POSTGRES_PORT")

    

setting = Setting()

