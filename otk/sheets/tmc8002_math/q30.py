"""ข้อ 30 — The fixed points of the fourfold tent are 2k/15 and 2k/17, so 2/n with n prime allows 3, 5 and 17: at most 17.

``check`` runs the steps for every prime below 1000; n is the number of steps."""
from fractions import Fraction

PARAMS = {'n': 4}
ANSWER = 17
VARIANTS = [{'n': 3}]


def solve(n=4):
    best = 0
    for m in (2 ** n - 1, 2 ** n + 1):
        for p in range(3, m + 1):
            if m % p == 0 and all(p % d for d in range(2, p)):
                best = max(best, p)
    return best


def check(n=4):
    good = []
    for p in range(3, 1000):
        if any(p % d == 0 for d in range(2, int(p ** 0.5) + 1)):
            continue
        y = Fraction(2, p)
        for _ in range(n):
            y = 2 * y if 2 * y <= 1 else 2 * (1 - y)
        if y == Fraction(2, p):
            good.append(p)
    return max(good)
