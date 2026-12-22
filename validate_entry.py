"""Validate the forgetting-to-reply excuse entry."""

from pathlib import Path


def load_entry(path):
    entry_path = Path(path)
    if not entry_path.exists():
        raise FileNotFoundError(f"Missing generated entry: {entry_path}")
    return entry_path.read_text(encoding="utf-8").strip()


def check_entry(text):
    lines = [line for line in text.splitlines() if line.strip()]
    checks = {
        "one_line": len(lines) == 1,
        "not_empty": bool(text),
        "reasonable_length": 20 <= len(text) <= 300,
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"Entry failed checks: {', '.join(failed)}")
    return checks


def summarise(text):
    return {"words": len(text.split()), "characters": len(text)}


if __name__ == "__main__":
    print("Entry validation passed:", check_entry(load_entry("entry.txt")))
