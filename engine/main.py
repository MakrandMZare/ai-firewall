from detectors.pii import detect_pii
from detectors.injection import detect_injection
from detectors.toxicity import detect_toxicity
from decision import apply_policy
from explain import explain
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def analyze(prompt):
    risks = detect_pii(prompt) + detect_injection(prompt) + detect_toxicity(prompt)
    decision = apply_policy(risks)
    return {
        "decision": decision,
        "promptModified": prompt,
        "risks": risks,
        "explanation": explain(risks)
    }
