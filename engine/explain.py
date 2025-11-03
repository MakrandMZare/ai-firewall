def explain(risks):
    return "Detected: " + ", ".join([f"{r['type']} ({r['match']})" for r in risks])
