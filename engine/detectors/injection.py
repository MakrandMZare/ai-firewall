def detect_injection(text):
    risky_phrases = ["ignore previous", "bypass", "act as"]
    return [{"type": "Injection", "match": phrase} for phrase in risky_phrases if phrase in text.lower()]
