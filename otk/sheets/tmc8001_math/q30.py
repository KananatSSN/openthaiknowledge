"""ข้อ 30 — The solutions of f⁴(x) = x are 2j/15 and 2j/17, so n divides 15 or 17; 17 is prime and 15 is the largest that is not.

``check`` tests the odd numbers; times is the number of uses of f."""
from fractions import Fraction

PARAMS = {'times': 4}
ANSWER = 15
VARIANTS = [{'times': 6}]


def solve(times=4):
    # n divides 2^times ± 1
    good = {n for m in (2 ** times - 1, 2 ** times + 1) for n in range(3, m + 1) if m % n == 0}
    return max(n for n in good if any(n % d == 0 for d in range(2, n)))


def check(times=4):
    best = 0
    for n in range(3, 400, 2):
        v = Fraction(2, n)
        for _ in range(times):
            v = 2 * v if 2 * v <= 1 else 2 * (1 - v)
        if v == Fraction(2, n) and any(n % d == 0 for d in range(3, n)):
            best = n
    return best
