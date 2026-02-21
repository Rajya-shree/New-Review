import re

EMAIL_REGEX = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
PHONE_REGEX = r"\+?\d[\d\s\-]{8,}\d"


def mask_pii(text: str) -> str:
    """
    Masks emails and phone numbers to enforce fairness and compliance.
    """
    text = re.sub(EMAIL_REGEX, "[EMAIL_REDACTED]", text)
    text = re.sub(PHONE_REGEX, "[PHONE_REDACTED]", text)
    return text
