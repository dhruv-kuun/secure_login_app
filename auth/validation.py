import re

def validate_username(username: str) -> bool:
    # Alphanumeric and underscores, 3-20 characters
    if not re.match(r"^[a-zA-Z0-9_]{3,20}$", username):
        return False
    return True

def validate_password(password: str) -> bool:
    # Minimum 8 characters, at least one letter and one number
    if len(password) < 8:
        return False
    if not re.search(r"[a-zA-Z]", password) or not re.search(r"\d", password):
        return False
    return True
