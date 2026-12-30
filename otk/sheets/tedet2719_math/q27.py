"""ข้อ 27 — 168 cows: 28 + 24 + 21.

``check`` tries the numbers of cows; f lists the denominators."""
from math import lcm

PARAMS = {'f': (6, 7, 8)}
ANSWER = 73
VARIANTS = [{'f': (3, 7, 8)}]


def solve(f=(6, 7, 8)):
    cows = lcm(*f)
    assert cows <= 200 < 2 * cows
    return sum(cows // d for d in f)


def check(f=(6, 7, 8)):
    fit = [n for n in range(1, 201) if all(n % d == 0 for d in f)]
    return sum(fit[0] // d for d in f) if len(fit) == 1 else None

