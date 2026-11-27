from sqlalchemy import Column, Float, Integer, String
from .database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    author = Column(String, nullable=True)
    publication_year = Column(Integer, nullable=True)
    isbn = Column(String, nullable=True)
    genre = Column(String, nullable=True)
    rating = Column(Float, nullable=True)
    language = Column(String, nullable=True)
    image_url = Column(String, nullable=True)
