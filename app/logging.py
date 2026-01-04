import logging
import structlog
from app.config import Settings

def setup_logging():
    log_level = getattr(logging, Settings.log_level.upper(), logging.INFO)
    logging.basicConfig(level=log_level)

    structlog.configure(
        wrapper_class=structlog.make_filtering_bound_logger(log_level),
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.JSONRenderer(),
        ],
    )

setup_logging()
logger = structlog.get_logger()