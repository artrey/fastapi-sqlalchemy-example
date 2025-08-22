import os

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    log_level: str = os.getenv("LOG_LEVEL", "WARNING")

    postgres_host: str = os.getenv("POSTGRES_HOST", "localhost")
    postgres_port: int = int(os.getenv("POSTGRES_PORT", 5432))
    postgres_name: str = os.getenv("POSTGRES_NAME", "supaplan")
    postgres_user: str = os.getenv("POSTGRES_USER", "supaplan")
    postgres_password: str = os.getenv("POSTGRES_PASSWORD", "supaplan")
    postgres_ssl_mode: str = os.getenv("POSTGRES_SSL_MODE", "prefer")

    cors_allow_origins: list[str] = os.getenv("CORS_ALLOW_ORIGINS", "*").split(",")

    jwt_secret: str = os.getenv("JWT_SECRET", "secret")
    jwt_lifetime: int = int(os.getenv("JWT_LIFETIME", 86400))

    google_client_id: str = os.getenv("GOOGLE_CLIENT_ID")
    google_client_secret: str = os.getenv("GOOGLE_CLIENT_SECRET")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def platform_dsn(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_name}"
            f"?ssl={self.postgres_ssl_mode}"
        )


settings = Settings()
