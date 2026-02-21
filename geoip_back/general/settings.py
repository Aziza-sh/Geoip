from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    POSTGRES_USER: str = "coder-geoip"
    POSTGRES_PASSWORD: str = "coder-geoip"
    POSTGRES_DB: str = "coder-geoip"
    POSTGRES_HOST: str = "147.45.213.227"
    POSTGRES_PORT: int = 5432

    BATCH_SIZE: int = 100
    LOG_LEVEL: str = "INFO"

    # Публичное бесплатное API
    FALLBACK_API_URL: str = "http://ip-api.com/json/{ip}"
    # Задержка между запросами к внешнему API (сек)
    FALLBACK_RATE_LIMIT: float = 0.5
    # Сколько потоков для параллельных HTTP-запросов
    FALLBACK_MAX_WORKERS: int = 8

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+psycopg2://{self.POSTGRES_USER}:"
            f"{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:"
            f"{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )


settings = Settings()
