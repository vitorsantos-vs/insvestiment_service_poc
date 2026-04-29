import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings, setup_logging
from app.database import Base, SessionLocal, engine
from app.routes.custodia import router as custodia_router
from app.seed import seed_database

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    settings = get_settings()
    setup_logging(settings.log_level)

    logger.info("Criando tabelas no banco de dados...")
    Base.metadata.create_all(bind=engine)

    logger.info("Executando seed de dados iniciais...")
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()

    logger.info("Aplicacao iniciada com sucesso!")
    yield
    logger.info("Aplicacao encerrada.")


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        description=settings.app_description,
        version=settings.app_version,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(custodia_router)

    @app.get("/health", tags=["Health"], summary="Verifica saude da aplicacao")
    def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()