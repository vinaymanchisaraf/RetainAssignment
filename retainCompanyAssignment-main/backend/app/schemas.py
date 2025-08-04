from pydantic import BaseModel

class URLBase(BaseModel):
    original_url: str

class URL(URLBase):
    short_code: str
    clicks: int
    
    class Config:
        orm_mode = True