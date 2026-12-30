"""Deskline 1C SDK for Python.

Sync and async clients, zero runtime dependencies, Python 3.9 or
later. See the package README for examples.
"""

from .client import RESOURCES, DesklineC1cClient, BoundC1cConsumer, __version__
from .async_client import AsyncBoundC1cConsumer, AsyncDesklineC1cClient
from .errors import APIConnectionError, APIConnectionTimeoutError, DesklineError
from .webhooks import verify_webhook_signature

__all__ = [
    "RESOURCES",
    "AsyncBoundC1cConsumer",
    "AsyncDesklineC1cClient",
    "BoundC1cConsumer",
    "DesklineC1cClient",
    "APIConnectionError",
    "APIConnectionTimeoutError",
    "DesklineError",
    "__version__",
    "verify_webhook_signature",
]
