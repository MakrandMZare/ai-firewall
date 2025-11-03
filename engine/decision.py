from .policies.policy_manager import load_rules

def apply_policy(risks):
    rules = load_rules()
    for risk in risks:
        if risk["type"] in rules["block"]:
            return "block"
        elif risk["type"] in rules["redact"]:
            return "redact"
    return "warn"
