#!/usr/bin/env python3
"""Spam-Pineapple Midnight Fried Rice — pantry rescue card.

Nine minutes, one pan, zero fresh food: a cold microwave rice pouch,
tinned Spam and tinned pineapple become a glossy sweet-salty fry.
The card below is the whole entry; this runner checks it against the
1-1000 character gate and writes it to the output folder.
"""

import os
import sys
from pathlib import Path

CARD = """SPAM-PINEAPPLE MIDNIGHT FRIED RICE — 9 min, 1 pan, no fresh food
Serves 1. Ratio rice:Spam:pineapple = 184:57:43.
Need: 184 g microwave rice pouch, unheated; 57 g Spam, 1 cm cubes; 43 g tinned pineapple, drained, 9 ml juice saved; 11 ml soy sauce; 6 ml oil; 1.2 g garlic powder; 0.8 g chilli flakes; 2 g sugar.
1. Fry Spam in oil, medium-high, 3 minutes till edges crisp; do not stir for 90 seconds — contact makes the crust.
2. Add pineapple; fry 90 seconds till golden spots appear and its sugars catch.
3. Crumble in cold rice from the pouch; press flat, leave 60 seconds, then toss, breaking every clump.
4. Soy, saved pineapple juice, sugar, garlic, chilli over the top; toss 45 seconds till glossy. Eat from the pan.
Pro tip: cold pouch rice is the rescue — hot rice steams into clumps, cold grains fry separate; pineapple juice plus sugar lacquers Spam like char siu.
Swap: tinned ham or corned beef; tinned peaches if pineapple is gone."""


def check(card: str) -> None:
    if not 600 <= len(card) <= 950:
        raise SystemExit(f"card is {len(card)} chars, outside the 600-950 brief")
    for needed in ("184:57:43", "Pro tip:", "Swap:"):
        if needed not in card:
            raise SystemExit(f"card is missing {needed!r}")
    steps = [line for line in card.splitlines() if line[:2] in {"1.", "2.", "3.", "4."}]
    if len(steps) != 4:
        raise SystemExit(f"card has {len(steps)} numbered steps, expected 4")


def main() -> int:
    check(CARD)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CARD + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(CARD)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
