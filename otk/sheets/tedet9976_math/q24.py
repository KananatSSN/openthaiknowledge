"""ข้อ 24 — 1 + 2 + 0. The answer is the option number.

``check`` tries all cards; r is the remainder."""
from itertools import product

PARAMS = {'r': 3}
ANSWER = 3
VARIANTS = [{'r': 1}]


def solve(r=3):
    # all four remainders add up to 6
    return (6 - r - 1) % 4 + 1


def check(r=3):
    fits = {k for k in range(1, 5) if any((a + b + c) % 4 == r for a, b, c in product(*(range(j, 25, 4) for j in range(1, 5) if j != k)))}
    return fits.pop() if len(fits) == 1 else 5

