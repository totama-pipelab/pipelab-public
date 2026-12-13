"""pipelab web API.

A deliberately small FastAPI application. It is the payload of a CI/CD security
lab: the interesting part is the chain that builds and deploys it, not the app.

Exposes:
    GET /health -> liveness probe, returns HealthResponse
    GET /       -> application identity, returns AppInfo
"""

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

APP_NAME = "pipelab"
APP_VERSION = "0.1.0"

app = FastAPI(title=APP_NAME, version=APP_VERSION)


class HealthResponse(BaseModel):
    """Body of the liveness probe: always "ok" while the process serves requests."""

    status: Literal["ok"]


class AppInfo(BaseModel):
    """Identity of the running application: its name and semantic version."""

    app: str
    version: str


@app.get("/health")
def health() -> HealthResponse:
    """Report that the process is alive. Takes no input, returns HealthResponse."""
    return HealthResponse(status="ok")


@app.get("/")
def root() -> AppInfo:
    """Return the application name and version. Takes no input, returns AppInfo."""
    return AppInfo(app=APP_NAME, version=APP_VERSION)
