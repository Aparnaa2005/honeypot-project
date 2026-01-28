from typing import Dict, List, Tuple

KEYWORD_WEIGHTS: Dict[str, int] = {
    "urgent": 2,
    "immediately": 2,
    "verify": 2,
    "account blocked": 3,
    "suspended": 2,
    "upi": 2,
    "otp": 3,
    "bank account": 2,
    "kyc": 2,
    "payment": 2,
    "link": 2,
    "click": 2,
    "reward": 1,
    "offer": 1,
    "refund": 1,
}


def detect_scam(text: str) -> Tuple[List[str], int]:
    text_lower = text.lower()
    indicators: List[str] = []
    score = 0

    for kw, weight in KEYWORD_WEIGHTS.items():
        if kw in text_lower:
            indicators.append(kw)
            score += weight

    return indicators, score
