# lower.py
# app/routes/lower.py
from fastapi import APIRouter
from app.schemas import TextRequest, TextResponse

router = APIRouter(prefix="/lower", tags=["Lowercase Service"])

@router.post("/convert", response_model=TextResponse)
def convert_to_lower(request: TextRequest):
    converted_text = request.text.lower()
    return TextResponse(
        original=request.text,
        converted=converted_text
    )
