from datetime import datetime

from pydantic import BaseModel, ConfigDict, HttpUrl


class LinkCreate(BaseModel):
    url: HttpUrl
    author: str | None = None


class LinkRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    code: str
    url: str
    clicks: int
    created_at: datetime
    author: str | None = None
