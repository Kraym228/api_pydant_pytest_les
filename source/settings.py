# source/settings.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

class Settings(BaseSettings):
    base_url: str 
    auth_username: str 
    password: str 
    ENVRIRONMENT: str = "dev"
    

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parent.parent / ".env.test",
        env_file_encoding='utf-8',
        extra='ignore',
        case_sensitive=False
    )
        
settings = Settings()