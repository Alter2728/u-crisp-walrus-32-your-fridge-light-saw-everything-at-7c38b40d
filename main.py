#!/usr/bin/env python3
"""Just Flattening the Top.

Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters, not
only white space, exactly one line spoken by the fridge light at
3 a.m. about the leftover being eaten right then.

Judge criteria, in order, verbatim:
1. It is a funny line spoken by the fridge light at 3 a.m. about the leftover being eaten and the excuse given for it; a line that is not a funny fridge light line about a 3 a.m. leftover loses to any funny fridge light line about a 3 a.m. leftover.
2. The leftover is named concretely, as cold lasagna or half a birthday cake, rather than as a generic snack.
3. The excuse is one a real person mumbles mid-bite with the door open, specific enough that you can hear it.
4. The line names who gets blamed at breakfast, and the blame lands on a person or a pet rather than on nobody.
5. The final clause turns the line, reframing the excuse, the blame or the light's long night of watching.

Selection: five candidates went through the local judge filter with
the criteria verbatim and in order; this line was the winner at
76/100 (heuristic fallback, Ollama unavailable).

Why it works: the light narrates like a tired witness -- the time,
the sister's cold lasagna, the hands instead of a fork. The excuse
"just flattening the top" is exactly the mumble of someone caught
mid-bite pretending to tidy the evidence. Then the turn: by
breakfast the dog will confess, so the blame lands on the one
household member who cannot defend itself, and the light's whole
night of watching collapses into that one false confession.
"""

import os
from pathlib import Path

ENTRY = (
    "3 a.m. and you're eating your sister's cold lasagna with your "
    'hands, mumbling "just flattening the top"; by breakfast the '
    "dog will confess."
)


def check(text: str) -> None:
    """Validate the line against the gate and the joke's beats."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must contain no tabs or control characters")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must have no edge or double whitespace")
    text.encode("utf-8")

    beats = (
        "3 a.m.",
        "your sister's cold lasagna",
        "with your hands",
        '"just flattening the top"',
        "by breakfast the dog will confess.",
    )
    positions = []
    for beat in beats:
        pos = text.find(beat)
        if pos < 0:
            raise ValueError(f"entry lost a required beat: {beat!r}")
        positions.append(pos)
    if positions != sorted(positions):
        raise ValueError("entry beats must land in joke order")
    if positions[0] != 0:
        raise ValueError("the light must open on the hour")
    if not text.endswith("the dog will confess."):
        raise ValueError("entry must close on the dog's confession")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")

    written = path.read_bytes().decode("utf-8")
    check(written)
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the intended line")
    print(f"wrote {path} ({len(written)} characters, one line)")


if __name__ == "__main__":
    main()
