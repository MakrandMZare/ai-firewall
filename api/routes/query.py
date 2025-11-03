from fastapi import APIRouter, Request
from engine.main import analyze

router = APIRouter()

@router.post("/v1/query")
async def query(request: Request):
    data = await request.json()
    return analyze(data["prompt"])
