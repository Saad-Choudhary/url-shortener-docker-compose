from pydantic import BaseModel


class URLCreate(BaseModel):
    url: str


class URLResponse(BaseModel):
    original_url: str
    short_code: str