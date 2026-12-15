# Convenience commands. The normal workflow is simply:
#   docker compose up --build

.PHONY: up down rebuild logs test

up:
	docker compose up --build

down:
	docker compose down

rebuild:
	docker compose down
	docker compose build --no-cache
	docker compose up

logs:
	docker compose logs -f

test:
	docker compose run --rm backend pytest -q
