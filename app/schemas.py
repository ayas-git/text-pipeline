# schemas.py
# app/schemas.py
from pydantic import BaseModel

class TextRequest(BaseModel):
    text: str

class TextResponse(BaseModel):
    original: str
    converted: str
