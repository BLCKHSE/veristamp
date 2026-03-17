from fastapi import FastAPI

from middleware import LoggerMiddleware
from routers import healthRouter
from settings import Settings  # noqa: F401


def main() -> FastAPI:
    app: FastAPI = FastAPI()

    app.add_middleware(LoggerMiddleware)

    app.include_router(prefix='/api/health', router=healthRouter)
    return app


app: FastAPI = main()
