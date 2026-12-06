#!/usr/bin/env python3
"""One-line roast of overhyped AI agents. No network, no input, no randomness."""
import os

ENTRY = "Your AI agent hired three sub-agents, a dashboard, and a roadmap, yet still asks you to paste the error message yourself."

HEDGING = ("maybe", "perhaps", "might", "could", "probably")


def main():
    # Self-check gate: single line, 1-160 chars, ends with ".", no hedging.
    assert 1 <= len(ENTRY) <= 160, f"length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry is whitespace only"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.endswith("."), "entry must end with a period"
    lowered = ENTRY.lower()
    for word in HEDGING:
        assert word not in lowered, f"hedging word found: {word}"
    # Binds the roast's distinctive punchline: the agent still needs the user
    # to paste the error message itself.
    assert "paste the error message yourself" in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
