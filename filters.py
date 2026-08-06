import re

# Gane links da usernames
AD_PATTERNS = [
    r"https?://\S+",
    r"t\.me/\S+",
    r"telegram\.me/\S+",
    r"@\w+",
]

def contains_ad(text: str) -> bool:
    if not text:
        return False

    text = text.lower()

    for pattern in AD_PATTERNS:
        if re.search(pattern, text):
            return True

    return False
