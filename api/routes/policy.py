from fastapi import APIRouter
from engine.policies.policy_manager import load_rules

router = APIRouter()

@router.get("/v1/policy")
def get_policy():
    return load_rules()
