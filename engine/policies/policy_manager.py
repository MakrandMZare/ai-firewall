import json

def load_rules():
    with open("engine/policies/rules.json") as f:
        return json.load(f)
