#!/usr/bin/env python3
"""Write a midnight pantry rescue recipe card to the output path."""
import os
import sys
from pathlib import Path

# A hot, salty-sour bowl built entirely from cupboard staples: instant
# noodles for body, peanut butter for the sauce, tinned sardines fried
# crisp for protein and crunch. No fresh shopping, one pan plus a pot.
CARD_LINES = [
    "Midnight Peanut-Chilli Noodles, Sardine Crumble (1 bowl, 10 min)",
    "You need: 85g instant noodles (+seasoning); 1 tbsp peanut butter; "
    "2 tsp soy; 1 tsp vinegar/lime; 1-2 tsp chilli crisp; 1 tsp sugar; "
    "100g tinned sardines, drained; 80g frozen peas; 1 tsp oil.",
    "1. Whisk peanut butter, soy, vinegar, chilli, sugar, half the "
    "seasoning + 3 tbsp hot water to a thin-honey consistency.",
    "2. Boil noodles + peas in 500ml water 2m30s, just shy of soft. "
    "Save 100ml cooking water; drain.",
    "3. Meanwhile fry sardines in oil, medium-high, 2 min/side, "
    "breaking into crisp chunks; dust with rest of seasoning.",
    "4. Toss noodles in sauce off heat, adding cooking water "
    "1 tbsp at a time until glossy, not soupy.",
    "5. Top with sardines and extra chilli. Eat straight from the bowl.",
    "Pro tip: starchy noodle water is the emulsifier - add it before any "
    "extra oil, or the peanut sauce turns greasy and splits instead of clinging.",
]


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1
               else os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(CARD_LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
