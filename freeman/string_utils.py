"""String utility functions."""

import re
from typing import Dict, List


def reverse(s: str) -> str:
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in s.split())


def count_words(s: str) -> int:
    """Count the number of words in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    words = s.split()
    return len(words)


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to a maximum length, adding a suffix if truncated."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if max_length < len(suffix):
        raise ValueError("max_length must be >= length of suffix")
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def slugify(s: str) -> str:
    """Convert a string to a URL-friendly slug."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def char_frequency(s: str) -> Dict[str, int]:
    """Return a dictionary of character frequencies."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    freq: Dict[str, int] = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq


def extract_emails(text: str) -> List[str]:
    """Extract email addresses from text."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


def caesar_cipher(text: str, shift: int) -> str:
    """Apply Caesar cipher to text with given shift."""
    if not isinstance(text, str):
        raise TypeError("First argument must be a string")
    if not isinstance(shift, int):
        raise TypeError("Shift must be an integer")
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)
