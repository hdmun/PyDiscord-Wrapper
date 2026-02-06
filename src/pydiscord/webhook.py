import os
import json
import time
import requests
from typing import Optional, List
from dotenv import load_dotenv
from .models import Embed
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

    def __init__(self, url: str, max_retries: int = 3):
        if not url:
            raise WebhookError("Webhook URL must be provided.")
        self.url = url
        self.max_retries = max_retries

    @classmethod
    def from_env(cls, env_var: str = "DISCORD_WEBHOOK_URL", max_retries: int = 3) -> 'WebhookClient':
        """
        Creates a WebhookClient using an environment variable.
        
        Args:
            env_var: The name of the environment variable containing the Webhook URL.
            max_retries: Maximum number of retries for rate limits.
            
        Returns:
            An instance of WebhookClient.
        """
        load_dotenv()
        url = os.getenv(env_var)
        if not url:
            raise WebhookError(f"Environment variable '{env_var}' not found.")
        return cls(url, max_retries=max_retries)

    def _request(self, method: str, url: str, **kwargs) -> requests.Response:
        """
        Interal method to perform requests with retry logic for rate limits.
        """
        retries = 0
        while retries <= self.max_retries:
            response = requests.request(method, url, **kwargs)
            
            if response.status_code == 429:
                retry_after = response.json().get("retry_after", 1)
                # Exponential backoff: retry_after or (2^retries)
                wait_time = max(retry_after, (2 ** retries))
                time.sleep(wait_time)
                retries += 1
                continue
                
            return response
        
        return requests.request(method, url, **kwargs) # One last try

    def send(
        self, 
        content: Optional[str] = None, 
        embeds: Optional[List[Embed]] = None,
        file: Optional[str] = None,
        username: Optional[str] = None, 
        avatar_url: Optional[str] = None
    ) -> bool:
        """
        Sends a message to the webhook.
        
        Args:
            content: The message content.
            embeds: A list of Embed objects.
            file: Path to a file to upload.
            username: Optional override for the webhook's username.
            avatar_url: Optional override for the webhook's avatar.
            
        Returns:
            True if successful.
        """
        if not content and not embeds and not file:
            raise WebhookError("Content, embeds, or file must be provided.")

        payload = {}
        if content:
            payload["content"] = content
        if embeds:
            payload["embeds"] = [e.to_dict() for e in embeds]
        if username:
            payload["username"] = username
        if avatar_url:
            payload["avatar_url"] = avatar_url

        try:
            if file:
                if not os.path.exists(file):
                    raise WebhookError(f"File not found: {file}")
                
                with open(file, 'rb') as f:
                    files = {'file': f}
                    response = self._request(
                        "POST",
                        self.url, 
                        data={'payload_json': json.dumps(payload)},
                        files=files
                    )
            else:
                response = self._request("POST", self.url, json=payload)
            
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
