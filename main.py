"""Seven-Second Hug Day: one tiny invented holiday for today.

Composes the entry from its name and celebration, validates it against
the competition gate (one line, 1-140 characters, name plus a way to
celebrate), and writes it to /output/entry.txt.
"""

import os
import sys

NAME = "Seven-Second Hug Day"
CELEBRATION = (
    "hug someone you trust for seven full seconds, counting aloud; "
    "they'll let go first \u2014 that's the ceremony."
)
MAX_CHARS = 140
FILLER = ("just", "really", "very", "simply", "basically", "literally")


def compose(name: str, celebration: str) -> str:
    """Join the holiday name and its celebration into one line."""
    name = " ".join(name.split())
    celebration = " ".join(celebration.split())
    if not name.endswith("Day"):
        raise ValueError("a tiny holiday needs a name ending in 'Day'")
    if not celebration:
        raise ValueError("a tiny holiday needs a way to celebrate it")
    return f"{name}: {celebration}"


def validate(entry: str) -> str:
    """Hold the entry to the gate: one line, 1-140 chars, not blank."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over {MAX_CHARS}")
    if ": " not in entry:
        raise ValueError("entry must pair a name with a celebration")
    words = {word.strip(".,;:!?").lower() for word in entry.split()}
    padding = words.intersection(FILLER)
    if padding:
        raise ValueError(f"entry carries filler: {sorted(padding)}")
    # The count promised in the name must be the count you celebrate.
    name, celebration = entry.split(": ", 1)
    promised = name.split("-", 1)[0].lower()
    if promised not in celebration.lower():
        raise ValueError("celebration must keep the name's promise")
    return entry


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    entry = validate(compose(NAME, CELEBRATION))
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"{entry} ({len(entry)} chars) -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
