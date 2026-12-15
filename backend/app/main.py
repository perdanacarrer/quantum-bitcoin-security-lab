"""FastAPI application entrypoint.

Refuses to start if configured with a mainnet RPC endpoint (see config.py).
"""
from __future__ import annotations

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import (
    routes_bitcoin,
    routes_classical,
    routes_ecc,
    routes_grover,
    routes_pqc,
    routes_resources,
    routes_shor,
    routes_timeline,
)
from .config import get_settings

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("qbsl")

settings = get_settings()

app = FastAPI(
    title="Quantum Bitcoin Security Research Lab",
    version="0.1.0",
    description=(
        "Educational quantum-cryptography laboratory. Synthetic/toy parameters only. "
        "Does not contact Bitcoin mainnet or handle real keys."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

for r in (
    routes_ecc.router,
    routes_classical.router,
    routes_shor.router,
    routes_grover.router,
    routes_resources.router,
    routes_bitcoin.router,
    routes_pqc.router,
    routes_timeline.router,
):
    app.include_router(r, prefix="/api")


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "security_mode": settings.security_mode}