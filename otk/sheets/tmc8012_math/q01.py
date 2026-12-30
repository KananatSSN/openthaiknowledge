"""ข้อ 1 — All four logarithms are positive and different: four elements.

``check`` evaluates them; first is the number in I."""
from math import log

PARAMS = {'first': 2}
ANSWER = 4
VARIANTS = [{'first': 0.5}]


def solve(first=2):
    return len({n for n in (first, 25, 256, 2566) if n > 1})


def check(first=2):
    return len({v for v in (log(n) / log(2023) for n in (first, 25, 256, 2566)) if v > 0})
