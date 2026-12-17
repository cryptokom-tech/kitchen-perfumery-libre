#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short, simple DIY perfume recipe (an original inspired-by
interpretation of Libre's public notes, not the proprietary formula)
to /output/entry.txt. The recipe lists every ingredient in grams for
one small 10 ml bottle, with mixing and maceration steps and one
patch-test safety note.
"""

import os

ENTRY = """Libre at the Kitchen Table — an original inspired-by blend (not the YSL formula) for one 10 ml bottle.

Top: lavender 1.0 g, mandarin 0.8 g, blackcurrant 0.5 g, petitgrain 0.5 g.
Heart: lavender 0.8 g, orange blossom 0.7 g, jasmine 0.6 g.
Base: musk 0.5 g, vanilla 0.6 g, cedar 0.4 g, ambergris 0.2 g.
Carrier: perfumer's alcohol 3.4 g. Total: 10.0 g.

Mix: stir the oils into the alcohol in a small glass bottle, cap and shake 30 seconds. Rest 14 days in a cool dark cupboard, shaking gently once a day. Strain if cloudy, then pour into a spray bottle.

Patch test: dab one drop on your inner wrist, wait 24 hours, and skip it if your skin turns red or itchy."""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
