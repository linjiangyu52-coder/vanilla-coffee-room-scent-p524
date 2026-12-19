#!/usr/bin/env python3
"""Write a vanilla-coffee room scent recipe to /output/entry.txt.

The idea: warm coarse salt and toasted jasmine rice act as a slow,
dry heat carrier. No water to dilute the aroma, no solvents, and
nothing goes on skin -- it perfumes the room from a bowl.
"""

import os

TITLE = "Vanilla & Cracked Coffee over Warm Toasted-Rice Salt"

INGREDIENTS = (
    "120 g coarse salt; 30 g jasmine rice; 18 g whole medium-roast "
    "coffee beans, each cracked once; 1 vanilla pod (3 g), split, cut "
    "in 1 cm pieces; 6 g cocoa nibs; 4 g dried orange peel; 5 g dark "
    "brown sugar; 0.5 g cardamom."
)

STEPS = [
    "Toast rice dry, medium heat, 4 min, till pale gold and nutty; set aside.",
    "Warm salt in same pan, lowest heat, 5 min: hot, never smoking.",
    "Off heat, stir in all else; cover 2 min so vanilla blooms into the salt.",
    "Spoon into a heatproof bowl; stir every 15 min, rewarm 2 min on low once if it fades.",
]

SCENT = (
    "Warm salt and rice release scent slowly: coffee dark, vanilla "
    "creamy beneath, cocoa, orange and cardamom lifting it, never "
    "sugary. Room only, never on skin or eaten; never leave pan alone."
)

MAX_CHARS = 800


def build_entry() -> str:
    lines = [TITLE, "", f"One small room, 60-90 min: {INGREDIENTS}", ""]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines += ["", SCENT]
    text = "\n".join(lines).strip() + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, limit is {MAX_CHARS}")
    lowered = text.lower()
    for required in ("vanilla", "coffee", "room only", "never on skin"):
        if required not in lowered:
            raise ValueError(f"entry is missing {required!r}")
    for banned in ("vodka", "ethanol", "rubbing alcohol", "essential oil"):
        if banned in lowered:
            raise ValueError(f"entry must not mention {banned!r}")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters, title: {TITLE}")


if __name__ == "__main__":
    main()
