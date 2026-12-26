from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Response schema for the health-check endpoint."""

    status: Literal["ok"]
    app_name: str
    version: str
    environment: str
