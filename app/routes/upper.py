# upper.py
# app/routes/upper.py
from fastapi import APIRouter
from app.schemas import TextRequest, TextResponse

router = APIRouter(prefix="/upper", tags=["Uppercase Service"])

@router.post("/convert", response_model=TextResponse)
def convert_to_upper(request: TextRequest):
    converted_text = request.text.upper()
    return TextResponse(
        original=request.text,
        converted=converted_text
    )
