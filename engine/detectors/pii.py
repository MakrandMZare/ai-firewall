import re
import spacy

nlp = spacy.load("en_core_web_sm")

def detect_pii(text):
    risks = []
    if re.search(r"\b\d{3}-\d{2}-\d{4}\b", text):
        risks.append({"type": "PII", "match": "SSN"})
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ in ["PERSON", "EMAIL", "GPE"]:
            risks.append({"type": "PII", "match": ent.text})
    return risks
