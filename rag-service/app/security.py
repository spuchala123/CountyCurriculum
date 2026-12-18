import secrets

from fastapi import Depends, Header, HTTPException, status

from app.config import Settings, get_settings


def require_service_token(
    x_service_token: str | None = Header(default=None),
    settings: Settings = Depends(get_settings),
) -> None:
    """Only the orchestrator talks to this service; it presents a shared token."""
    if not x_service_token or not secrets.compare_digest(
        x_service_token, settings.service_token
    ):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "invalid service token")
