# # Think of it as creating a type-checked .env parser:
# it reads your .env file
# converts each value to correct type
# applies rules
# stores them in one cached object
# Your code stays clean and predictable.

from functools import lru_cache
from typing import List

from pydantic import AnyHttpUrl, Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )

    database_url: AnyHttpUrl = Field(alias="DATABASE_URL")
    secret_key: SecretStr = Field(alias="SECRET_KEY", min_length=32)
    allowed_origins: List[AnyHttpUrl] = Field(alias="ALLOWED_ORIGINS")

    # 1) Convert comma-separated string → list
    @field_validator("allowed_origins", mode="before")
    def split_origins(cls, value):
        if isinstance(value, str):
            return [v.strip() for v in value.split(",") if v.strip()]
        return value

    # 2) Enforce at least one origin
    @field_validator("allowed_origins")
    def validate_non_empty(cls, value):
        if not value:
            raise ValueError("ALLOWED_ORIGINS must contain at least one origin")
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
