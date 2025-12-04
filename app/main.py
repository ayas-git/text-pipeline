# main.py
# app/main.py
from fastapi import FastAPI
from app.routes import upper, lower

app = FastAPI(
    title="Text Converter API",
    description="Simple FastAPI app with two services: uppercase & lowercase",
    version="1.0.0"
)

app.include_router(upper.router)
app.include_router(lower.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
