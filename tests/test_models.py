from src.pydiscord.models import Embed

def test_embed_methods():
    embed = Embed() \
        .set_title("Title") \
        .set_description("Desc") \
        .set_url("http://google.com") \
        .set_color(12345)
    
    assert embed.title == "Title"
    assert embed.description == "Desc"
    assert embed.url == "http://google.com"
    assert embed.color == 12345

def test_embed_to_dict():
    embed = Embed() \
        .set_title("Test") \
        .add_field("Field", "Value")
    
    data = embed.to_dict()
    assert data["title"] == "Test"
    assert len(data["fields"]) == 1
    assert data["fields"][0]["name"] == "Field"
    assert data["fields"][0]["value"] == "Value"
