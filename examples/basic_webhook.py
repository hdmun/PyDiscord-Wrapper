from src.pydiscord import WebhookClient, WebhookError

def main():
    # Example usage (will fail if URL is invalid)
    try:
        # For testing purposes, we use a dummy URL
        client = WebhookClient("https://discord.com/api/webhooks/dummy/dummy")
        print("WebhookClient initialized.")
        
        # This will likely raise a NotFoundError or WebhookError
        # but it shows the code is runnable.
        # client.send("Hello from pydiscord!")
        
    except WebhookError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
