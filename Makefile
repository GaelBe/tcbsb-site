# Raccourcis de développement. `make help` liste les cibles.
.DEFAULT_GOAL := help
PORT ?= 8000

.PHONY: help install run migrate seed demo test lint fmt ci superuser up down logs

help: ## Affiche cette aide
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

install: ## Installe les dépendances et crée .env si absent
	uv sync
	@test -f .env || (cp .env.example .env && echo ".env créé depuis .env.example")

run: ## Lance le serveur de développement (PORT=8000)
	uv run python manage.py runserver $(PORT)

migrate: ## Applique les migrations
	uv run python manage.py migrate

seed: ## Charge le contenu repris du site actuel
	uv run python manage.py seed_content

demo: install migrate ## Base de démo complète + comptes admin/moderateur (mots de passe affichés)
	uv run python manage.py seed_content --demo-users

superuser: ## Crée un compte administrateur
	uv run python manage.py createsuperuser

test: ## Lance les tests
	uv run pytest

lint: ## Vérifie le style (ruff)
	uv run ruff check .
	uv run ruff format --check .

fmt: ## Corrige le style (ruff)
	uv run ruff check --fix .
	uv run ruff format .

ci: lint ## Équivalent local de la CI
	uv run python manage.py makemigrations --check --dry-run
	uv run pytest

up: ## Lance la pile Docker (PostgreSQL + Gunicorn)
	docker compose up -d --build

down: ## Arrête la pile Docker
	docker compose down

logs: ## Journaux de la pile Docker
	docker compose logs -f
