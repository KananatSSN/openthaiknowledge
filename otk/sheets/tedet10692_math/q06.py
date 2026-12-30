"""ข้อ 6 — The left piles have 1 cube each, the right ones 2 and 3.

``check`` tries all heights; f is the height 2 of the front seen from the right."""
from itertools import product

PARAMS = {'f': 2}
ANSWER = 7
VARIANTS = [{'f': 1}]


def solve(f=2):
    return 1 + 1 + f + 3


def check(f=2):
    out = set()
    for fl, fr, bl, br in product((1, 2, 3), repeat=4):
        if (max(fl, bl), max(fr, br)) == (1, 3) and (max(fl, fr), max(bl, br)) == (f, 3):
            out.add(fl + fr + bl + br)
    return out.pop() if len(out) == 1 else None

