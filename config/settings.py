from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql://user:pass@localhost:5432/pricing_db"
    
    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    
    # Memcached
    MEMCACHED_HOST: str = "localhost"
    MEMCACHED_PORT: int = 11211
    
    # OpenAI
    OPENAI_API_KEY: str
    
    # Anthropic
    ANTHROPIC_API_KEY: Optional[str] = None
    
    # Vector Store
    PINECONE_API_KEY: Optional[str] = None
    PINECONE_ENV: str = "production"
    PINECONE_INDEX: str = "pricing-embeddings"
    
    class Config:
        env_file = ".env"

settings = Settings()