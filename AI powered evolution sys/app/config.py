from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database Configuration
    DATABASE_URL: str = (
        "postgresql://postgres:password@localhost:5432/answer_evaluation"
    )

    # AI Model Configuration
    MODEL_NAME: str = (
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # API Configuration
    API_TITLE: str = "AI Answer Evaluation System"
    API_VERSION: str = "1.0.0"

    # Grading Configuration
    MAX_SCORE: int = 10
    SIMILARITY_THRESHOLD: float = 0.70

    # MLflow Configuration
    MLFLOW_TRACKING_URI: str = (
        "http://localhost:5000"
    )

    # Logging Configuration
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()