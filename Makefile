.PHONY: install up down logs test lint

install:
	pip install -r requirements-dev.txt

up:
	docker compose -f deploy/docker-compose.yml up -d --build

down:
	docker compose -f deploy/docker-compose.yml down

logs:
	docker compose -f deploy/docker-compose.yml logs -f api

test:
	pytest tests/ -v

lint:
	ruff check src/ tests/
