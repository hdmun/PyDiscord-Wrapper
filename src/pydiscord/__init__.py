from .webhook import WebhookClient
from .exceptions import (
    DiscordException,
    WebhookError,
    HTTPError,
    UnauthorizedError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ServerError
)

__version__ = "0.1.0"
__all__ = [
    "WebhookClient",
    "DiscordException",
    "WebhookError",
    "HTTPError",
    "UnauthorizedError",
    "ForbiddenError",
    "NotFoundError",
    "RateLimitError",
    "ServerError"
]
