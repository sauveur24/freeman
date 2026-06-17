"""File utility functions."""

import csv
import json
import os
from typing import Any, Dict, List, Optional


def read_text(filepath: str) -> str:
    """Read the entire contents of a text file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_text(filepath: str, content: str) -> None:
    """Write content to a text file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    if not isinstance(content, str):
        raise TypeError("Content must be a string")
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def read_json(filepath: str) -> Any:
    """Read and parse a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath: str, data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath: str) -> List[Dict[str, str]]:
    """Read a CSV file and return a list of dictionaries."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(
    filepath: str, data: List[Dict[str, str]], fieldnames: Optional[List[str]] = None
) -> None:
    """Write a list of dictionaries to a CSV file."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    if not data:
        raise ValueError("Data must not be empty")
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def file_exists(filepath: str) -> bool:
    """Check if a file exists."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    return os.path.isfile(filepath)


def get_file_size(filepath: str) -> int:
    """Get the size of a file in bytes."""
    if not isinstance(filepath, str):
        raise TypeError("Filepath must be a string")
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def list_files(directory: str, extension: Optional[str] = None) -> List[str]:
    """List files in a directory, optionally filtering by extension."""
    if not isinstance(directory, str):
        raise TypeError("Directory must be a string")
    if not os.path.isdir(directory):
        raise FileNotFoundError(f"Directory not found: {directory}")
    files = []
    for entry in os.listdir(directory):
        full_path = os.path.join(directory, entry)
        if os.path.isfile(full_path):
            if extension is None or entry.endswith(extension):
                files.append(entry)
    return sorted(files)
