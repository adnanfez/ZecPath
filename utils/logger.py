from __future__ import annotations

from logging import Logger

from utils.logging_config import get_logger as _get_logger
from utils.logging_config import setup_logging


def get_logger(name: str) -> Logger:
    """Return a configured logger instance.

    Args:
        name: Logger name, generally module `__name__`.

    Returns:
        Configured logger instance.
    """
    return _get_logger(name)


__all__ = ["get_logger", "setup_logging"]
