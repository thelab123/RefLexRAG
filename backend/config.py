from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # LLM Configuration
    llm_provider: str = "openai"
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    
    # Application Settings
    max_pdfs: int = 3
    chroma_persist_dir: str = "./chroma_db"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    environment: str = "development"
    
    # Reflection settings
    reflection_enabled: bool = True
    max_reflection_iterations: int = 2
    quality_threshold: float = 0.7
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
