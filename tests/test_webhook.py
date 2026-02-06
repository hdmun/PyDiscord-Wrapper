import pytest
from unittest.mock import patch, MagicMock
from src.pydiscord.webhook import WebhookClient
from src.pydiscord.exceptions import WebhookError

@patch("src.pydiscord.webhook.WebhookClient._request")
def test_webhook_send_success(mock_request):
    mock_response = MagicMock()
    mock_response.status_code = 204
    mock_request.return_value = mock_response

    client = WebhookClient("http://dummy.url")
    assert client.send(content="test") is True

@patch("src.pydiscord.webhook.WebhookClient._request")
def test_webhook_send_failure(mock_request):
    mock_response = MagicMock()
    mock_response.status_code = 404
    mock_request.return_value = mock_response

    client = WebhookClient("http://dummy.url")
    # Should raise NotFoundError
    from src.pydiscord.exceptions import NotFoundError
    with pytest.raises(NotFoundError):
        client.send(content="test")

def test_webhook_init_error():
    with pytest.raises(WebhookError):
        WebhookClient("") 
