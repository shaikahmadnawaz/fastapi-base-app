# FastAPI Base App

Small backend-only FastAPI service used as the workload for [azure-aks-platform](https://github.com/shaikahmadnawaz/azure-aks-platform).

This repo is intentionally minimal. Its job is to provide a clean application that can be containerized, deployed to AKS, monitored, and rolled back safely.

## What This App Includes

- FastAPI backend only
- `/health`, `/ready`, `/version`, and `/metrics`
- simple example API endpoint
- environment-based config
- optional database readiness enforcement
- Dockerfile for image build
- simple pytest-based tests

## Repository Structure

```text
fastapi-base-app/
├── app/
├── scripts/
├── tests/
├── .github/workflows/
├── Dockerfile
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Quick Start

### Clone

```bash
git clone git@github.com:shaikahmadnawaz/fastapi-base-app.git
cd fastapi-base-app
```

### Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
fastapi dev app/main.py
```

### Run tests

```bash
bash scripts/test.sh
```

### Build image

```bash
docker build -t fastapi-base-app:dev .
```

### Runtime commands

```bash
# Development
fastapi dev app/main.py

# Production-style local run
fastapi run app/main.py --workers 2
```

## Configuration

Copy `.env.example` to `.env` when needed and adjust values for your environment.

Key settings:

- `APP_NAME`
- `APP_ENV`
- `APP_VERSION`
- `GIT_SHA`
- `DATABASE_URL`
- `DATABASE_REQUIRED`

## Branch Strategy

- Use one long-lived branch: `main`
- Use short-lived branches for work such as `feature/<name>` or `fix/<name>`
- Do not create permanent `dev`, `stage`, or `prod` branches for this repo

Environment promotion should happen through image tags and the platform repo, not separate app branches.

Typical image tags:

- `azureaksplatform.azurecr.io/fastapi-base-app:dev`
- `azureaksplatform.azurecr.io/fastapi-base-app:stage`
- `azureaksplatform.azurecr.io/fastapi-base-app:prod`

## Endpoints

- `GET /health`
- `GET /ready`
- `GET /version`
- `GET /metrics`
- `GET /api/v1/info`

## Relationship To The Platform Repo

- [fastapi-base-app](https://github.com/shaikahmadnawaz/fastapi-base-app): application code and image build
- [azure-aks-platform](https://github.com/shaikahmadnawaz/azure-aks-platform): Azure infrastructure, AKS runtime, manifests, rollout, and operations
