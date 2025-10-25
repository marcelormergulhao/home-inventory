"""Error handling and logging utilities."""

import logging
import sys
from typing import Any, Dict, Optional


class HomeInventoryError(Exception):
    """Base exception for home inventory operations."""
    pass


class ValidationError(HomeInventoryError):
    """Exception raised for validation failures."""
    pass


class DuplicateItemError(ValidationError):
    """Exception raised when attempting to add a duplicate item."""
    pass


class ItemNotFoundError(ValidationError):
    """Exception raised when attempting to update a non-existent item."""
    pass


class StorageError(HomeInventoryError):
    """Exception raised for storage-related errors."""
    pass


def setup_logging(level: int = logging.INFO, format_string: Optional[str] = None) -> None:
    """Setup logging configuration.

    Args:
        level: Logging level (e.g., logging.DEBUG, logging.INFO)
        format_string: Custom format string for log messages
    """
    if format_string is None:
        format_string = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    logging.basicConfig(
        level=level,
        format=format_string,
        handlers=[
            logging.StreamHandler(sys.stderr)
        ]
    )


def get_logger(name: str) -> logging.Logger:
    """Get a configured logger instance.

    Args:
        name: Logger name (typically __name__)

    Returns:
        Configured logger instance
    """
    return logging.getLogger(name)


def log_error(logger: logging.Logger, error: Exception, context: Optional[Dict[str, Any]] = None) -> None:
    """Log an error with optional context.

    Args:
        logger: Logger instance to use
        error: Exception that occurred
        context: Additional context information
    """
    message = f"{type(error).__name__}: {error}"
    if context:
        message += f" | Context: {context}"
    logger.error(message)


def log_operation(logger: logging.Logger, operation: str, details: Optional[Dict[str, Any]] = None) -> None:
    """Log a successful operation.

    Args:
        logger: Logger instance to use
        operation: Description of the operation
        details: Additional operation details
    """
    message = f"Operation completed: {operation}"
    if details:
        message += f" | Details: {details}"
    logger.info(message)
