#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry writer.

Writes the roast entry to output/entry.txt.
Stdlib only. No network, no input, no randomness.
"""

import os

ENTRY = "Your AI agent hired three sub-agents, a dashboard, and a roadmap, yet still asks you to paste the error message yourself."

MAX_LENGTH = 160


def resolve_output_path() -> str:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if base:
        return os.path.join(base, "output", "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def check_entry(text: str) -> None:
    lowered = text.lower()
    if "maybe" in lowered or "perhaps" in lowered or "sort of" in lowered:
        raise ValueError("entry must not hedge: no 'maybe', 'perhaps' or 'sort of'")
    if "paste the error message yourself" not in text:
        raise ValueError("entry punchline missing: must end on 'paste the error message yourself'")
    if "sub-agents" not in text:
        raise ValueError("entry must mention the sub-agents it roasted")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def validate_entry(text: str) -> None:
    if not (1 <= len(text) <= MAX_LENGTH):
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> None:
    validate_entry(ENTRY)
    check_entry(ENTRY)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
