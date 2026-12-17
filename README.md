# Crispy Mole-Bean Quesadilla — Midnight Pantry Rescue

![Python](https://img.shields.io/badge/python-3.13-blue)
![Entry](https://img.shields.io/badge/entry-943%20characters-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

Entry for the make.fun bounty
[Midnight Pantry Rescue Recipe Cards](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9):
one recipe card of 600–950 characters (hard cap 1000) with ingredients,
exact ratios, a step-by-step method and one pro tip, judged head to head
on usefulness, clarity and flavour.

## The card

A crispy black-bean and sweetcorn quesadilla built entirely from tins,
spices and fridge staples — zero fresh food, 9 minutes, 1 pan. The twist
is 0.6 g of cocoa with cumin and smoked paprika, which makes the beans
taste slow-cooked and mole-deep. The exact ratio is
beans : corn : cheese = 130 : 53 : 57, and the pro tip (pat the filling
dry first) is what keeps the tortilla crisp instead of steamed soggy.

Chosen from an 8-concept tournament: the field was saturated with
chilli-peanut noodles (1,387 of 3,575 titles), while quesadillas were
almost untouched (19 titles).

## Run

```bash
python3 -P -s main.py   # writes /output/entry.txt (943 characters)
```

`main.py` is deterministic, validates the card against the brief in code
(length, sections, exact quantities) and writes it to `/output/entry.txt`.
