"""ข้อ 5 — −2 ≤ x ≤ 8. The answer is the option number.

``check`` tests many x; r is the 5."""
from fractions import Fraction

PARAMS = {'r': 5}
ANSWER = 5
VARIANTS = [{'r': 6}]


def solve(r=5):
    return 5 if (Fraction(6 - r, 2), Fraction(6 + r, 2)) == (Fraction(1, 2), Fraction(11, 2)) else None


def check(r=5):
    test = (lambda v: -2 < v < 2, lambda v: -0.5 < v < 0.5, lambda v: -0.5 <= v <= 5.5, lambda v: 0.5 < v <= 5.5, lambda v: 0.5 <= v <= 5.5)
    ok = [k for k, f in enumerate(test, 1) if all(f((3 + x / 8) / 2) == (abs(x / 8 - 3) <= r) for x in range(-200, 201))]
    return ok[0] if len(ok) == 1 else None

