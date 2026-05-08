from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, ValidationError


class Settings(BaseSettings):
    # OpenAI
    api_key: str = Field(..., alias="API_KEY")
    model: str = Field(default="gpt-3.5-turbo", alias="MODEL")

    # tavily
    tavily_api_key: str = Field(..., alias="TAVILY_API_KEY")
    kaggle_api_key: str = Field(..., alias="KAGGLE_API_KEY")
    # ChromaDB
    chromadb_host: str = Field(..., alias="CHROMADB_HOST")
    chromadb_port: int = Field(..., alias="CHROMADB_PORT")
    chromadb_collection: str = Field(..., alias="CHROMADB_COLLECTION")

    # LangGraph
    langgraph_config_path: str = Field(..., alias="LANGGRAPH_CONFIG_PATH")

    # RAG
    rag_chunk_size: int = Field(default=512, alias="RAG_CHUNK_SIZE")
    rag_overlap: int = Field(default=64, alias="RAG_OVERLAP")

    model_config = SettingsConfigDict(env_prefix="APP_", extra="allow", env_file=".env", env_file_encoding="utf-8")


def get_config() -> Settings:
    try:
        return Settings() # type: ignore
    except ValidationError as e:
        print("Configuration error:", e)
        raise SystemExit(1)

