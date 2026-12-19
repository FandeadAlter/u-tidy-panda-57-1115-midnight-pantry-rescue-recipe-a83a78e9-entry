#!/usr/bin/env python3
"""Midnight pantry rescue recipe card: sardine kecap fried rice.

Assembles the card from named sections so each part (hook, ingredients,
method, pro tip) can be checked on its own, then writes it to
/output/entry.txt for the judge and prints it.
"""

import os

TITLE = "SARDINE KECAP FRIED RICE — 12 minutes, 1 pan, no shop"
HOOK = "Sweet, smoky, chilli-hot, crunchy — a tin, cold rice and hope. Serves 1."

INGREDIENTS = [
    "200g cold cooked rice (1 packed mug), loosened",
    "125g tin sardines in tomato sauce, undrained",
    "1 egg + pinch of salt, beaten; 1 tbsp oil",
    "1 tbsp kecap manis; 1 tsp each sambal and vinegar",
    "1/2 tsp garlic powder; 2 tbsp bawang goreng; 10g kerupuk",
]

METHOD = [
    "1. Medium-high heat: scramble egg in oil 30-40 seconds, still soft; tip onto plate.",
    "2. Same pan: sardines + all their sauce + garlic powder; break up, fry 2 minutes till dark and thick.",
    "3. Rice in, press flat, leave 60 seconds for crispy bits; toss 1 minute.",
    "4. Sambal and vinegar in; drizzle kecap round hot pan edge; toss 1 minute; fold egg back.",
    "5. Off heat: bawang goreng over, crush kerupuk on top. Eat from the pan.",
]

PRO_TIP = "Pro tip: kecap on bare hot metal caramelises in seconds — smoke, not soggy rice. Kerupuk last: steam kills crunch fast."


def build_card() -> str:
    lines = [TITLE, HOOK, "", "You need:"]
    lines += [f"- {item}" for item in INGREDIENTS]
    lines += ["", "Method:"] + METHOD + ["", PRO_TIP]
    return "\n".join(lines)


def main() -> None:
    card = build_card()
    assert 600 <= len(card) <= 950, f"card is {len(card)} chars, outside 600-950"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(card)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(card)
    print(card)
    print(f"\n[{len(card)} characters]")


if __name__ == "__main__":
    main()
