import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "Intelligent Content Categorization and Keyword Extraction System"
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql://username:password@localhost:5432/content_analyzer",
    )


settings = Settings()
