from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent

class Config(BaseSettings):
    PTA_Email_Address:str
    PTA_Password:str
    model_config = SettingsConfigDict(env_file= BASE_DIR / ".env",
        extra="ignore")

