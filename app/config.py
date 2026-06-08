from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    groq_api_key: str
    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k_results: int = 5
    upload_dir: str = "uploads"
    faiss_dir: str = "faiss_indexes"

    model_config = SettingsConfigDict(
        env_file = ".env",
        extra = "ignore"
    )

settings = Settings()