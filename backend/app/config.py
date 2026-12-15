"""Application configuration with explicit educational-only guardrails."""
from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    security_mode: Literal["EDUCATIONAL_ONLY"] = Field(
        default="EDUCATIONAL_ONLY",
        description="Must be EDUCATIONAL_ONLY. The app refuses any other value.",
    )
    cors_origins: str = Field(default="http://localhost:5173,http://localhost:3000")
    log_level: str = Field(default="INFO")

    # Explicitly forbidden. If set, startup fails.
    bitcoin_rpc_url: str | None = Field(default=None)

    @field_validator("security_mode")
    @classmethod
    def _enforce_security_mode(cls, v: str) -> str:
        if v != "EDUCATIONAL_ONLY":
            raise ValueError(
                "SECURITY_MODE must be EDUCATIONAL_ONLY. This project cannot "
                "operate against real Bitcoin infrastructure."
            )
        return v

    @field_validator("bitcoin_rpc_url")
    @classmethod
    def _forbid_rpc(cls, v: str | None) -> str | None:
        if v:
            raise ValueError(
                "BITCOIN_RPC_URL must not be set. This laboratory never connects "
                "to a Bitcoin node, mainnet or otherwise."
            )
        return v

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()