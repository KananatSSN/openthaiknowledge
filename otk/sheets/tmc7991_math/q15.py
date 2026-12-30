"""ข้อ 15 — (4x² − 1)(2^(x + 1) − 2^(|x − 3| + 4)) = 0 up to a factor, so x = ±1/2 or x ≥ 3: no negative whole number.

``check`` tests the negative whole numbers exactly; q puts x²/q² in the place of x²."""
from fractions import Fraction

PARAMS = {'q': 1}
ANSWER = 0
VARIANTS = [{'q': 4}]


def solve(q=1):
    # x²/q² = 1/4: x = −q/2
    return 1 if q % 2 == 0 else 0


def check(q=1):
    count = 0
    for x in range(-60, 0):
        w = Fraction(x * x, q * q)
        count += w * Fraction(2) ** (x + 1) + Fraction(2) ** (abs(x - 3) + 2) == w * Fraction(2) ** (abs(x - 3) + 4) + Fraction(2) ** (x - 1)
    return count
