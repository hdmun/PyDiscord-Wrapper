import os
import json
import time
import requests
import logging
from typing import Optional, List, Dict, Any
from .models import Embed
from .exceptions import (
    HTTPError,
    UnauthorizedError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ServerError,
    DiscordException
)

logger = logging.getLogger(__name__)

class DiscordClient:
    """
    A client for interacting with the Discord REST API using a Bot Token.
    """
    BASE_URL = "https://discord.com/api/v10"

    def __init__(self, token: str, max_retries: int = 3):
        if not token:
            raise DiscordException("Bot token must be provided.")
        self.token = token
        self.max_retries = max_retries
        self.headers = {
            "Authorization": f"Bot {self.token}",
            "Content-Type": "application/json"
        }

    def _request(self, method: str, url: str, **kwargs) -> requests.Response:
        """
        Interal method to perform requests with retry logic for rate limits.
        """
        retries = 0
        while retries <= self.max_retries:
            try:
                response = requests.request(method, url, **kwargs)
                
                if response.status_code == 429:
                    retry_after = response.json().get("retry_after", 1)
                    wait_time = max(retry_after, (2 ** retries))
                    logger.warning(f"Rate limited. Retrying in {wait_time}s (Attempt {retries + 1}/{self.max_retries})")
                    time.sleep(wait_time)
                    retries += 1
                    continue
                
                logger.debug(f"{method} {url} - Status: {response.status_code}")
                return response
            except requests.RequestException as e:
                logger.error(f"Request failed: {e}")
                raise e
        
        logger.error(f"Max retries exceeded for {method} {url}")
        return requests.request(method, url, **kwargs)

    def send_message(
        self, 
        channel_id: str, 
        content: Optional[str] = None, 
        embeds: Optional[List[Embed]] = None,
        file: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Sends a message to a specific channel.
        
        Args:
            channel_id: The ID of the channel to send the message to.
            content: The message content.
            embeds: A list of Embed objects.
            file: Path to a file to upload.
            
        Returns:
            The raw response from Discord API.
        """
        if not content and not embeds and not file:
            raise DiscordException("Content, embeds, or file must be provided.")

        url = f"{self.BASE_URL}/channels/{channel_id}/messages"
        payload = {}
        if content:
            payload["content"] = content
        if embeds:
            payload["embeds"] = [e.to_dict() for e in embeds]

        logger.info(f"Sending message to channel {channel_id}")
        if content:
            logger.debug(f"Content: {content[:50]}...")

        try:
            if file:
                if not os.path.exists(file):
                    logger.error(f"File not found: {file}")
                    raise DiscordException(f"File not found: {file}")
                
                logger.debug(f"Uploading file: {file}")
                with open(file, 'rb') as f:
                    files = {'file': f}
                    # For Bot API, payload_json is used for the JSON part of multipart
                    response = self._request(
                        "POST",
                        url, 
                        headers={"Authorization": f"Bot {self.token}"},
                        data={'payload_json': json.dumps(payload)},
                        files=files
                    )
            else:
                response = self._request("POST", url, headers=self.headers, json=payload)
            
            self._handle_response(response)
            logger.info("Message sent successfully.")
            return response.json()
        except requests.RequestException as e:
            logger.error(f"Failed to send message: {e}")
            raise DiscordException(f"Request failed: {str(e)}")

    def _handle_response(self, response: requests.Response):
        """
        Handles the HTTP response and raises appropriate exceptions.
        """
        if response.status_code in [200, 201, 204]:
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
