from pydantic import BaseModel, Field


class ReportRequest(BaseModel):
    environment: str = Field(..., min_length=1)
