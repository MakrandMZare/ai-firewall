def detect_toxicity(text):
    if "hate" in text.lower():
        return [{"type": "Toxicity", "match": "hate"}]
    return []
