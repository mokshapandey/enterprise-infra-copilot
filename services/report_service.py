import json
import logging

from models.report_models import StructuredReport
from services.llm_service import ask_ollama
from services.metrics_service import read_metrics


logger = logging.getLogger(__name__)


class ReportValidationError(Exception):
    pass


def parse_llm_json_response(raw_response):
    try:
        report = json.loads(raw_response)
    except json.JSONDecodeError as error:
        raise ReportValidationError("The LLM returned invalid JSON.") from error

    try:
        return StructuredReport(**report)
    except ValueError as error:
        raise ReportValidationError("The LLM response did not match the report schema.") from error


def generate_infrastructure_report(environment):
    metrics = read_metrics()

    prompt = f"""
You are an infrastructure health analyst.

The user requested a health report for this environment: {environment}

Review these infrastructure metrics and return only valid JSON.

Do not include markdown.
Do not include explanatory text outside the JSON object.

The JSON object must use this exact schema:
{{
  "overall_health": "healthy | warning | critical",
  "risk_score": 0,
  "critical_issues": ["issue one", "issue two"],
  "warnings": ["warning one", "warning two"],
  "recommendations": ["recommendation one", "recommendation two"]
}}

Rules:
- overall_health must be one of: healthy, warning, critical.
- risk_score must be an integer from 0 to 100.
- critical_issues must be a list of strings.
- warnings must be a list of strings.
- recommendations must be a list of strings.

Metrics:
{json.dumps(metrics, indent=2)}
"""

    logger.info("Sending metrics to LLM for environment: %s", environment)
    raw_response = ask_ollama(prompt)
    return parse_llm_json_response(raw_response)
