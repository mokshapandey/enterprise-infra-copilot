import json
import logging

from config.settings import METRICS_FILE


logger = logging.getLogger(__name__)


def read_metrics():
    logger.info("Reading metrics from %s", METRICS_FILE)

    with open(METRICS_FILE, "r") as file:
        return json.load(file)
