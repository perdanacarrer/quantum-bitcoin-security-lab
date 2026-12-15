# Quantum Bitcoin Security Research Lab

**Educational quantum-cryptography laboratory.** This project does not recover real
Bitcoin private keys, interact with Bitcoin mainnet, construct unauthorized
transactions, or provide a mechanism for stealing cryptocurrency.

## Run everything with ONE command

From the project root:

```bash
docker compose up --build
```

That's it.

The Docker Compose stack automatically:

1. Builds the Python backend image.
2. Installs backend dependencies.
3. Runs the complete backend test suite (`pytest -q`) inside the backend container.
4. Starts FastAPI only if all tests pass.
5. Waits until `/api/health` reports healthy.
6. Builds the frontend image and installs its npm dependencies.
7. Starts the Vite frontend.
8. Proxies `/api` requests from the frontend to the backend container.

Open:

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- Backend health: http://localhost:8000/api/health
- API docs: http://localhost:8000/docs

## Stop

Press:

```text
Ctrl+C
```

Or from another terminal:

```bash
docker compose down
```

## What happens if tests fail?

The backend container exits instead of starting FastAPI. The frontend waits for a
healthy backend, so the stack does not present a partially working application.

## Architecture

- **Backend:** Python 3.12, FastAPI, Pydantic, NumPy, SymPy, pytest
- **Frontend:** React + TypeScript + Vite
- **Container orchestration:** Docker Compose

### Backend modules

- `backend/app/crypto/toy_ecc.py` — elliptic-curve arithmetic over small prime fields
- `backend/app/crypto/classical_dlog.py` — toy brute-force and baby-step giant-step solvers
- `backend/app/crypto/toy_shor.py` — educational toy order-finding/factorisation demonstration
- `backend/app/crypto/grover_demo.py` — analytical quadratic-speedup model
- `backend/app/crypto/resource_estimator.py` — analytical quantum resource model
- `backend/app/guardrails.py` — rejects real Bitcoin credentials/infrastructure

## Security model

The application is permanently restricted to:

```text
SECURITY_MODE=EDUCATIONAL_ONLY
```

It refuses Bitcoin RPC configuration and does not accept real private keys, WIF
keys, extended keys, seed phrases, or real blockchain infrastructure.

## Development note

You do **not** need to create a Python virtual environment, install npm
dependencies manually, run pytest manually, or start Uvicorn/Vite manually.

The supported workflow is simply:

```bash
docker compose up --build
```

For a clean rebuild:

```bash
docker compose down
docker compose build --no-cache
docker compose up
```
