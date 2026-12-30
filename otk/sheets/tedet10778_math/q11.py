"""ข้อ 11 — The front left pile has 3 cubes; three of the other piles have 1 or 2.

``check`` tries all heights; r is the height 2 of the right column."""
from itertools import product

PARAMS = {'r': 2}
ANSWER = 5
VARIANTS = [{'r': 1}]


def solve(r=2):
    # a = middle left, m = middle right, f = front right, each 1 or 2
    return sum(max(a, m) == 2 and max(m, f) == r for a in (1, 2) for m in (1, 2) for f in (1, 2))


def check(r=2):
    n = 0
    for back, ml, mm, mr, fl, fm, fr in product((1, 2, 3), repeat=7):
        front = (max(back, ml, fl), max(mm, fm), max(mr, fr))
        side = (max(fl, fm, fr), max(ml, mm, mr), back)
        n += front == (3, 1, r) and side == (3, 2, 1)
    return n

