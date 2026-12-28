import re, string

def extract_answer(raw):
    # Assignment rule: remove all * first, then take text after last Answer: marker.
    cleaned = (raw or "").replace("*", "")
    matches = list(re.finditer(r"Answer\s*:", cleaned, flags=re.IGNORECASE))
    if not matches:
        return ""
    return cleaned[matches[-1].end():].strip()

def normalize_squad(text):
    text = (text or "").lower()
    text = "".join(ch for ch in text if ch not in string.punctuation)
    words = [w for w in text.split() if w not in {"a", "an", "the"}]
    return " ".join(words)

def score_squad(extracted, answers):
    golds = (answers or {}).get("text", []) or []
    if golds:
        pred = normalize_squad(extracted)
        return float(any(pred == normalize_squad(g) for g in golds))
    return float(normalize_squad(extracted) == "not found")
