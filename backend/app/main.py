from os import environ
from pathlib import Path
import sqlite3

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.application.explanation_profile import ExplanationProfile
from app.infrastructure.analysis_database import AnalysisDatabase
from app.infrastructure.analysis_read import AnalysisNotFound
from app.presentation.analyses import ApiError, router as analyses_router
from app.presentation.explanations import router as explanations_router
from app.presentation.health import router as health_router
from app.domain.knowledge import KnowledgeError


def create_app(
    database_path: Path | None = None, *, explanation_profile: ExplanationProfile | None = None,
) -> FastAPI:
    application = FastAPI(title="OSS License Compliance System")
    default_path = Path(__file__).resolve().parent.parent / ".data" / "analyses.sqlite3"
    application.state.database = AnalysisDatabase(database_path or Path(environ.get("OSS_DATABASE_PATH", default_path)))

    application.state.explanation_profile = explanation_profile

    @application.exception_handler(ApiError)
    async def api_error(_request: Request, error: ApiError) -> JSONResponse:
        return JSONResponse(error.payload, status_code=error.status)

    @application.exception_handler(AnalysisNotFound)
    async def not_found(_request: Request, _error: AnalysisNotFound) -> JSONResponse:
        error = ApiError(404, "ANALYSIS_NOT_FOUND", "Analiz kaydı bulunamadı.")
        return JSONResponse(error.payload, status_code=error.status)

    @application.exception_handler(RequestValidationError)
    async def invalid_request(_request: Request, _error: RequestValidationError) -> JSONResponse:
        error = ApiError(422, "INVALID_REQUEST", "İstek alanı veya analiz kimliği geçersiz.")
        return JSONResponse(error.payload, status_code=error.status)

    @application.exception_handler(sqlite3.Error)
    @application.exception_handler(OSError)
    @application.exception_handler(KnowledgeError)
    async def storage_error(_request: Request, _error: Exception) -> JSONResponse:
        error = ApiError(500, "STORAGE_ERROR", "Yerel analiz kaydı işlenemedi.")
        return JSONResponse(error.payload, status_code=error.status)

    application.include_router(health_router)
    application.include_router(analyses_router)
    application.include_router(explanations_router)
    return application


app = create_app()
