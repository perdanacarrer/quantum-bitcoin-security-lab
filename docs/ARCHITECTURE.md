# Architecture

The project is a small monorepo with a Python FastAPI backend and a React +
TypeScript + Vite frontend, orchestrated by docker-compose.

- The backend exposes only `/api/*` routes. All crypto logic lives under
  `app/crypto/` and is pure, deterministic, and unit-testable.
- All user-supplied strings pass through `app/guardrails.py::assert_synthetic`
  before being used. This is the single chokepoint for rejecting real-world
  Bitcoin material.
- `app/config.py` enforces `SECURITY_MODE=EDUCATIONAL_ONLY` and forbids
  `BITCOIN_RPC_URL` at startup.
- The frontend is a thin dashboard that calls the backend and renders results.
  It does not implement any cryptography itself.