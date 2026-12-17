"""Midnight Pantry Rescue Recipe Cards entry.

Writes one recipe card (943 characters) to /output/entry.txt.
The card was chosen from an 8-concept tournament: the field was saturated
with chilli-peanut noodles, while a crispy black-bean quesadilla with a
cocoa-cumin "mole" twist was almost untouched, needs zero fresh food,
and gives a tired cook exact ratios, timings and one real pro tip.
"""

import os

ENTRY = """CRISPY MOLE-BEAN QUESADILLA — 9 min, 1 pan, no fresh food
Serves 1. Ratio beans:corn:cheese = 130:53:57.
Need: 1 large flour tortilla (62 g); 130 g tinned black beans, drained, rinsed; 53 g tinned sweetcorn, drained; 57 g grated cheddar/Jack; 2 g cumin; 1 g smoked paprika; 0.6 g cocoa; 0.7 g garlic powder; 1 g salt; 7 ml oil; 4 ml hot sauce.
1. Fork-mash a third of the beans; stir in the rest, corn, spices, cocoa, salt. Cocoa is the trick: beans taste mole-deep, never sweet.
2. Heat oil on medium 1 minute. Lay in tortilla; on one half: half the cheese, bean mix, remaining cheese. Fold, press gently.
3. Cook 2.5 minutes till deep golden and crisp; flip, 2 minutes more, till filling is hot. Cheese both sides glues it shut.
4. Rest 60 seconds — filling is lava — cut 4 wedges, drizzle hot sauce.
Pro tip: pat beans and corn dry 1 minute first; wet filling steams it soggy; dry crisps it.
Swap: any tinned bean; thawed frozen corn works."""


def validate(text):
    """Check the card against the brief (600-950 chars, hard cap 1000)."""
    assert text.strip(), "entry must not be blank"
    assert 600 <= len(text) <= 950, f"brief wants 600-950 chars, got {len(text)}"
    assert len(text) <= 1000, "hard gate cap is 1000 characters"
    for marker in ("Ratio", "Need:", "1.", "2.", "3.", "4.", "Pro tip:"):
        assert marker in text, f"missing card section: {marker}"
    lines = [line for line in text.splitlines() if line.strip()]
    assert len(lines) >= 8, "card must be laid out across several lines"
    # The exact ratio and the odd, precise quantities are the point of the
    # card: guard them so a later edit cannot silently round them away.
    for quantity in ("130:53:57", "62 g", "0.6 g cocoa", "2.5 minutes",
                     "60 seconds", "7 ml oil", "4 ml hot sauce"):
        assert quantity in text, f"missing exact quantity: {quantity}"
    assert "TODO" not in text and "lorem" not in text.lower()
    return text


def main():
    card = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(card + "\n")
    print(f"wrote {path}: {len(card)} characters")


if __name__ == "__main__":
    main()
