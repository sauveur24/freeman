"""Data validation utility functions."""

import re
from typing import Any, Dict, List


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip: str) -> bool:
    """Validate an IPv4 address."""
    if not isinstance(ip, str):
        raise TypeError("Input must be a string")
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements: >= 8 chars, at least one uppercase, one lowercase,
    one digit, and one special character.
    """
    if not isinstance(password, str):
        raise TypeError("Input must be a string")
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def validate_schema(data: Dict[str, Any], schema: Dict[str, type]) -> List[str]:
    """Validate a dictionary against a simple type schema.

    Returns a list of error messages. Empty list means valid.
    """
    errors = []
    for key, expected_type in schema.items():
        if key not in data:
            errors.append(f"Missing required field: {key}")
        elif not isinstance(data[key], expected_type):
            errors.append(
                f"Field '{key}' expected {expected_type.__name__}, "
                f"got {type(data[key]).__name__}"
            )
    return errors


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    if not isinstance(number, str):
        raise TypeError("Input must be a string")
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
        return False
    total = 0
    reverse_digits = digits[::-1]
    for i, digit in enumerate(reverse_digits):
        n = int(digit)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def is_valid_phone(phone: str) -> bool:
    """Validate a US phone number format."""
    if not isinstance(phone, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[\s\-().]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))
