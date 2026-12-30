"""ข้อ 10 — 243 = 3⁵ and 1250 = 2 · 5⁴ need five throws, 512 = 2⁹ is more than 4⁴, 840 contains 7; 648 = 6 · 6 · 6 · 3.

``check`` lists all throws; n is the number of throws."""
from itertools import product

PARAMS = {'n': 4}
ANSWER = 648
VARIANTS = [{'n': 5}]


def solve(n=4):
    def fits(v, k):
        return v == 1 if k == 0 else any(v % d == 0 and fits(v // d, k - 1) for d in range(1, 7))
    found = tuple(v for v in (243, 512, 648, 840, 1250) if fits(v, n))
    return found[0] if len(found) == 1 else found


def check(n=4):
    seen = {1}
    for _ in range(n):
        seen = {a * d for a, d in product(seen, range(1, 7))}
    found = tuple(v for v in (243, 512, 648, 840, 1250) if v in seen)
    return found[0] if len(found) == 1 else found

