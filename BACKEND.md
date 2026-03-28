# Backend

This directory contains the FastAPI backend used as the reference workload for AKS validation.

## Local Commands

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
fastapi dev app/main.py
```

## Test

```bash
bash scripts/test.sh
```

## Build

```bash
docker build -t fastapi-base-app:dev .
```

## Runtime Modes

```bash
# Development
fastapi dev app/main.py

# Production-style run
fastapi run app/main.py --workers 2
```
