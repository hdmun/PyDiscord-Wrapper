from typing import List, Optional, Dict, Any
from datetime import datetime

class Embed:
    """
    Represents a Discord Embed.
    """
    def __init__(self):
        self.title: Optional[str] = None
        self.description: Optional[str] = None
        self.url: Optional[str] = None
        self.color: Optional[int] = None
        self.timestamp: Optional[str] = None
        self.footer: Dict[str, str] = {}
        self.image: Dict[str, str] = {}
        self.thumbnail: Dict[str, str] = {}
        self.author: Dict[str, str] = {}
        self.fields: List[Dict[str, Any]] = []

    def set_title(self, title: str) -> 'Embed':
        self.title = title
        return self
    
    def set_description(self, description: str) -> 'Embed':
        self.description = description
        return self
    
    def set_url(self, url: str) -> 'Embed':
        self.url = url
        return self
    
    def set_color(self, color: int) -> 'Embed':
        self.color = color
        return self
    
    def set_timestamp(self, ts: Optional[datetime] = None) -> 'Embed':
        if ts is None:
            ts = datetime.utcnow()
        self.timestamp = ts.isoformat()
        return self

    def set_footer(self, text: str, icon_url: Optional[str] = None) -> 'Embed':
        self.footer = {"text": text}
        if icon_url:
            self.footer["icon_url"] = icon_url
        return self

    def set_image(self, url: str) -> 'Embed':
        self.image = {"url": url}
        return self

    def set_thumbnail(self, url: str) -> 'Embed':
        self.thumbnail = {"url": url}
        return self

    def set_author(self, name: str, url: Optional[str] = None, icon_url: Optional[str] = None) -> 'Embed':
        self.author = {"name": name}
        if url:
            self.author["url"] = url
        if icon_url:
            self.author["icon_url"] = icon_url
        return self

    def add_field(self, name: str, value: str, inline: bool = True) -> 'Embed':
        self.fields.append({
            "name": name,
            "value": value,
            "inline": inline
        })
        return self

    def to_dict(self) -> Dict[str, Any]:
        """
        Converts the embed to a dictionary for Discord API.
        """
        data = {}
        if self.title: data["title"] = self.title
        if self.description: data["description"] = self.description
        if self.url: data["url"] = self.url
        if self.color: data["color"] = self.color
        if self.timestamp: data["timestamp"] = self.timestamp
        if self.footer: data["footer"] = self.footer
        if self.image: data["image"] = self.image
        if self.thumbnail: data["thumbnail"] = self.thumbnail
        if self.author: data["author"] = self.author
        if self.fields: data["fields"] = self.fields
        return data
