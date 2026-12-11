"""ข้อ 18 — raise both sides to the power x(x + 2): 6^(x + 2) = (12 · 3ʸ)ˣ, i.e. 2^(x + 2) 3^(x + 2) = 2^(2x) 3^(x + xy). So x + 2 = 2x
(x = 2) and x + 2 = x + xy (y = 1): x + y = 3.

The answer is x + y for 6^(1/x) = (2ᵖ · 3^q · 3ʸ)^(1/(x + k)). ``solve`` matches the exponents of 2 and 3;
``check`` searches positive integers with exact integer powers."""

from fractions import Fraction

PARAMS = {'p': 2, 'q': 1, 'k': 2}
ANSWER = 3
VARIANTS = [{'k': 4}, {'p': 3, 'k': 4}, {'p': 2, 'q': 0, 'k': 3}]


def solve(p=2, q=1, k=2):
    x = Fraction(k, p - 1)
    y = (x + k) / x - q
    ok = x.denominator == 1 and y.denominator == 1 and x > 0 and y > 0
    return int(x + y) if ok else None


def check(p=2, q=1, k=2):
    hits = [(x, y) for x in range(1, 60) for y in range(1, 60)
            if 6 ** (x + k) == (2 ** p * 3 ** (q + y)) ** x]
    return sum(hits[0]) if len(hits) == 1 else None
