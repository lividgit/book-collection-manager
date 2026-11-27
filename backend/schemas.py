from pydantic import BaseModel, ConfigDict, Field


class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    author: str | None = None
    publication_year: int | None = None
    isbn: str | None = None
    genre: str | None = None
    rating: float | None = Field(default=None, ge=0, le=5)
    language: str | None = None
    image_url: str | None = None


class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=300)
    author: str | None = None
    publication_year: int | None = None
    isbn: str | None = None
    genre: str | None = None
    rating: float | None = Field(default=None, ge=0, le=5)
    language: str | None = None
    image_url: str | None = None


class BookResponse(BookCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
