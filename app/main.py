from contextlib import asynccontextmanager

from fastapi import FastAPI, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

from app.config import settings

request_counter = Counter(
    "fastapi_reference_app_http_requests_total",
    "Total HTTP requests handled by the FastAPI reference app.",
    ["method", "path"],
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)


@app.middleware("http")
async def capture_requests(request, call_next):
    request_counter.labels(method=request.method, path=request.url.path).inc()
    return await call_next(request)


@app.get("/")
def root():
    return {
        "service": settings.app_name,
        "status": "ok",
        "environment": settings.app_env,
        "version": settings.app_version,
        "docs": "/docs",
        "health": "/health",
        "ready": "/ready",
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    issues: list[str] = []
    if settings.database_required and not settings.database_url:
        issues.append("DATABASE_URL is required but not configured")

    return {
        "status": "ready" if not issues else "not_ready",
        "issues": issues,
        "environment": settings.app_env,
    }


@app.get("/version")
def version():
    return {
        "app_name": settings.app_name,
        "version": settings.app_version,
        "git_sha": settings.git_sha,
        "environment": settings.app_env,
    }


@app.get("/api/v1/info")
def info():
    return {
        "service": settings.app_name,
        "environment": settings.app_env,
        "database_configured": bool(settings.database_url),
    }


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
