import logging

from fastapi import APIRouter, HTTPException

from models.report_models import HealthResponse, ReportRequest, ReportResponse
from services.llm_service import LLMConnectionError
from services.report_service import ReportValidationError, generate_infrastructure_report


logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    logger.info("Health check requested")
    return {
        "status": "ok",
        "service": "infra-ai-report",
    }


@router.post("/generate-report", response_model=ReportResponse)
def generate_report(request: ReportRequest):
    logger.info("Report generation requested for environment: %s", request.environment)

    try:
        report = generate_infrastructure_report(request.environment)
    except LLMConnectionError as error:
        logger.exception("Ollama connection failed")
        raise HTTPException(status_code=503, detail=str(error)) from error
    except ReportValidationError as error:
        logger.exception("LLM report validation failed")
        raise HTTPException(status_code=502, detail=str(error)) from error

    return {
        "environment": request.environment,
        "report": report,
    }
