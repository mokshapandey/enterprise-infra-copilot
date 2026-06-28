import logging

import requests

from config.settings import OLLAMA_MODEL, OLLAMA_URL, REQUEST_TIMEOUT_SECONDS


logger = logging.getLogger(__name__)


class LLMConnectionError(Exception):
    pass


def ask_ollama(prompt):
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "format": "json",
        "stream": False,
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        raise LLMConnectionError("Unable to connect to Ollama.") from error

    logger.info("Received response from Ollama model: %s", OLLAMA_MODEL)
    data = response.json()
    return data["response"]
