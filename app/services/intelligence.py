import re
from typing import Dict, List

UPI_PATTERN = re.compile(r"\b[a-zA-Z0-9._-]{2,}@[a-zA-Z]{2,}\b")
PHONE_PATTERN = re.compile(r"\+?\d[\d\s-]{7,}\d")
URL_PATTERN = re.compile(r"https?://[^\s]+")
ACCOUNT_PATTERN = re.compile(r"\b\d{9,18}\b")
MASKED_ACCOUNT_PATTERN = re.compile(r"\b[0-9Xx]{4}[- ]?[0-9Xx]{4}[- ]?[0-9Xx]{4,6}\b")


def _normalize_phone(value: str) -> str:
    digits = re.sub(r"\D+", "", value)
    return f"+{digits}" if value.strip().startswith("+") else digits


def _clean_url(value: str) -> str:
    return value.rstrip(").,>]")


def _normalize_upi(value: str) -> str:
    return value.lower()


def extract_intelligence(texts: List[str]) -> Dict[str, List[str]]:
    bank_accounts: List[str] = []
    upi_ids: List[str] = []
    phishing_links: List[str] = []
    phone_numbers: List[str] = []
    suspicious_keywords: List[str] = []

    for text in texts:
        masked_accounts = MASKED_ACCOUNT_PATTERN.findall(text)
        raw_accounts = ACCOUNT_PATTERN.findall(text)
        bank_accounts.extend(masked_accounts)
        bank_accounts.extend(raw_accounts)

        upi_ids.extend([_normalize_upi(v) for v in UPI_PATTERN.findall(text)])
        phishing_links.extend([_clean_url(v) for v in URL_PATTERN.findall(text)])
        phone_numbers.extend([_normalize_phone(v) for v in PHONE_PATTERN.findall(text)])

        lowered = text.lower()
        for kw in [
            "urgent",
            "verify now",
            "account blocked",
            "account suspended",
            "otp",
            "kyc",
            "upi",
            "click",
            "payment",
            "refund",
            "reward",
        ]:
            if kw in lowered:
                suspicious_keywords.append(kw)

    # remove phone numbers from account list when they are pure 10-digit numbers
    phone_set = set(phone_numbers)
    bank_accounts = [a for a in bank_accounts if a not in phone_set]

    return {
        "bankAccounts": sorted(set(bank_accounts)),
        "upiIds": sorted(set(upi_ids)),
        "phishingLinks": sorted(set(phishing_links)),
        "phoneNumbers": sorted(set(phone_numbers)),
        "suspiciousKeywords": sorted(set(suspicious_keywords)),
    }
