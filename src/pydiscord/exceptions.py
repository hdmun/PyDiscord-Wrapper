class DiscordException(Exception):
    """Base exception for pydiscord"""
    pass

class WebhookError(DiscordException):
    """Base exception for Webhook related errors"""
    pass

class HTTPError(DiscordException):
    """Exception raised for HTTP errors"""
    def __init__(self, status_code, message):
        self.status_code = status_code
        self.message = message
        super().__init__(f"HTTP {status_code}: {message}")

class UnauthorizedError(HTTPError):
    """401 Unauthorized"""
    pass

class ForbiddenError(HTTPError):
    """403 Forbidden"""
    pass

class NotFoundError(HTTPError):
    """404 Not Found"""
    pass

class RateLimitError(HTTPError):
    """429 Too Many Requests"""
    pass

class ServerError(HTTPError):
    """5xx Server Error"""
    pass
