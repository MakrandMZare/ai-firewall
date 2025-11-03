from fastapi import APIRouter

router = APIRouter()

@router.get("/v1/logs")
def get_logs():
    return {"logs": []}  # Stub
