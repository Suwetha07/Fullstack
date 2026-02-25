from pydantic import BaseModel

class PostCreate(BaseModel):
    title: str
    content: str
    image_url: str | None = None

class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    image_url: str | None = None

    class Config:
        from_attributes = True  # use orm_mode=True if you’re on Pydantic v1