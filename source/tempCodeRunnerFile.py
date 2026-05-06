from pydantic_settings import BaseSettings 
from pathlib import Path
class Settings(BaseSettings):
    base_url : str 
    username : str 
    password : str 
    envrironment : str = "dev"
    
    class Config:
        env_file = Path(__file__).resolve().parent.parent / ".env.test"
        env_file_encoding = 'utf-8'
        
        
settings = Settings()

print(settings.base_url)