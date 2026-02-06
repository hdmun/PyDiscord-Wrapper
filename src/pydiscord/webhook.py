import os
import requests
from typing import Optional
from dotenv import load_dotenv
from .exceptions import (
    HTTPError,
    UnauthorizedError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ServerError,
    WebhookError
)

class WebhookClient:
    """
    A client for interacting with Discord Webhooks.
    """

    def __init__(self, url: str):
        if not url:
            raise WebhookError("Webhook URL must be provided.")
        self.url = url

    @classmethod
    def from_env(cls, env_var: str = "DISCORD_WEBHOOK_URL") -> 'WebhookClient':
        """
        Creates a WebhookClient using an environment variable.
        
        Args:
            env_var: The name of the environment variable containing the Webhook URL.
            
        Returns:
            An instance of WebhookClient.
        """
        load_dotenv()
        url = os.getenv(env_var)
        if not url:
            raise WebhookError(f"Environment variable '{env_var}' not found.")
        return cls(url)

    def send(self, content: str, username: Optional[str] = None, avatar_url: Optional[str] = None) -> bool:
        """
        Sends a message to the webhook.
        
        Args:
            content: The message content.
            username: Optional override for the webhook's username.
            avatar_url: Optional override for the webhook's avatar.
            
        Returns:
            True if successful.
        """
        payload = {
            "content": content
        }
        if username:
            payload["username"] = username
        if avatar_url:
            payload["avatar_url"] = avatar_url

        try:
            response = requests.post(self.url, json=payload)
            self._handle_response(response)
            return True
        except requests.RequestException as e:
            raise WebhookError(f"Request failed: {str(e)}")

    def _handle_response(self, response: requests.Response):
        """
        Handles the HTTP response and raises appropriate exceptions.
        """
        if response.status_code in [200, 204]:
            return

        status_code = response.status_code
        try:
            message = response.json().get("message", response.text)
        except Exception:
            message = response.text

        if status_code == 401:
            raise UnauthorizedError(status_code, message)
        elif status_code == 403:
            raise ForbiddenError(status_code, message)
        elif status_code == 404:
            raise NotFoundError(status_code, message)
        elif status_code == 429:
            raise RateLimitError(status_code, message)
        elif status_code >= 500:
            raise ServerError(status_code, message)
        else:
            raise HTTPError(status_code, message)
