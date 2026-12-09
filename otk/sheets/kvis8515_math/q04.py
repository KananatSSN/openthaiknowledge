"""ข้อ I.4 — 1,000,000 deposited at the start of each of 2563, 2564, 2565 at 1% compounded yearly: 10⁶(1.01 + 1.01² + 1.01³) = 3,060,401
at the end of 2565.

The answer is the balance. ``solve`` sums the geometric series; ``check`` runs the account year by year in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"P": 1000000, "r": 1, "years": 3}
ANSWER = 3060401
VARIANTS = [{"years": 1}, {"r": 5}, {"P": 200000, "r": 2, "years": 5}]


def solve(P=1000000, r=1, years=3):
    g = 1 + Fraction(r, 100)
    out = P * g * (g ** years - 1) / (g - 1)
    return int(out) if out.denominator == 1 else float(out)


def check(P=1000000, r=1, years=3):
    bal = Fraction(0)
    for _ in range(years):
        bal = (bal + P) * (1 + Fraction(r, 100))
    return int(bal) if bal.denominator == 1 else float(bal)
