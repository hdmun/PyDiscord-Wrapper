from src.pydiscord import WebhookClient, DiscordClient, Embed
import os
from dotenv import load_dotenv

def test_embed_builder():
    # Test method chaining
    embed = Embed() \
        .set_title("Phase 2 Test") \
        .set_description("Embed builder with method chaining is working!") \
        .set_color(0x00ff00) \
        .add_field("Field 1", "Value 1", inline=True) \
        .add_field("Field 2", "Value 2", inline=True) \
        .set_footer("pydiscord-wrapper", icon_url="https://github.com/fluidicon.png") \
        .set_timestamp()
    
    print("Embed dict created:")
    print(embed.to_dict())
    return embed

def main():
    load_dotenv()
    
    embed = test_embed_builder()
    
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
    if webhook_url:
        client = WebhookClient(webhook_url)
        # client.send(content="Testing Embed", embeds=[embed])
        print("WebhookClient send logic ready.")
    
    bot_token = os.getenv("DISCORD_BOT_TOKEN")
    if bot_token:
        rest_client = DiscordClient(bot_token)
        # rest_client.send_message(channel_id="YOUR_CHANNEL_ID", content="Testing REST Client", embeds=[embed])
        print("DiscordClient (REST API) ready.")

if __name__ == "__main__":
    main()
