"""Data conversion utility functions."""

from typing import Any, Dict, List


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    if not isinstance(celsius, (int, float)):
        raise TypeError("Input must be a number")
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("Input must be a number")
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    if not isinstance(km, (int, float)):
        raise TypeError("Input must be a number")
    if km < 0:
        raise ValueError("Distance cannot be negative")
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    if not isinstance(miles, (int, float)):
        raise TypeError("Input must be a number")
    if miles < 0:
        raise ValueError("Distance cannot be negative")
    return miles * 1.60934


def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds."""
    if not isinstance(kg, (int, float)):
        raise TypeError("Input must be a number")
    if kg < 0:
        raise ValueError("Weight cannot be negative")
    return kg * 2.20462


def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms."""
    if not isinstance(pounds, (int, float)):
        raise TypeError("Input must be a number")
    if pounds < 0:
        raise ValueError("Weight cannot be negative")
    return pounds * 0.453592


def hex_to_rgb(hex_color: str) -> tuple:
    """Convert hex color to RGB tuple."""
    if not isinstance(hex_color, str):
        raise TypeError("Input must be a string")
    hex_color = hex_color.lstrip("#")
    if len(hex_color) != 6:
        raise ValueError("Hex color must be 6 characters (excluding #)")
    try:
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
    except ValueError:
        raise ValueError("Invalid hex color string")
    return (r, g, b)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """Convert RGB values to hex color string."""
    for val, name in [(r, "r"), (g, "g"), (b, "b")]:
        if not isinstance(val, int):
            raise TypeError(f"{name} must be an integer")
        if val < 0 or val > 255:
            raise ValueError(f"{name} must be between 0 and 255")
    return f"#{r:02x}{g:02x}{b:02x}"


def flatten_list(nested: List[Any]) -> List[Any]:
    """Flatten a nested list into a single-level list."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def dict_to_query_string(params: Dict[str, Any]) -> str:
    """Convert a dictionary to a URL query string."""
    if not isinstance(params, dict):
        raise TypeError("Input must be a dictionary")
    parts = []
    for key, value in sorted(params.items()):
        parts.append(f"{key}={value}")
    return "&".join(parts)
