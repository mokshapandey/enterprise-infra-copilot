from pydantic import BaseModel, Field


class StructuredReport(BaseModel):
    overall_health: str
    risk_score: int = Field(..., ge=0, le=100)
    critical_issues: list[str]
    warnings: list[str]
    recommendations: list[str]


class ReportResponse(BaseModel):
    environment: str
    report: StructuredReport


class HealthResponse(BaseModel):
    status: str
    service: str
