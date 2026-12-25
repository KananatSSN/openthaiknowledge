"""ข้อ 9 — 1 − r³ = 1/3, r³ = 2/3. Then S₁₂ − S₆ = (4/9 − 16/81)L = (20/81)L, so statement 4 is the wrong one.

``part`` is S₃/L and ``claims`` the constants in the five statements (the third as 2/3). The answer lists the false ones.
``check`` adds terms of the series itself."""
from fractions import Fraction

PARAMS = {'part': Fraction(1, 3), 'claims': (Fraction(2, 3), Fraction(16, 81), Fraction(2, 3), Fraction(16, 81), Fraction(8, 27))}
ANSWER = (4,)
VARIANTS = [{'part': Fraction(1, 2)}, {'part': Fraction(1, 2), 'claims': (Fraction(1, 2), Fraction(1, 16), Fraction(1, 3), Fraction(3, 16), Fraction(1, 8))},
            {'claims': (Fraction(2, 3), Fraction(8, 27), Fraction(2, 3), Fraction(20, 81), Fraction(4, 9))}]


def solve(part, claims):
    q = 1 - part                                         # r³
    facts = (q, q ** 4, q, q ** 2 - q ** 4, q ** 3)
    return tuple(i for i, (f, c) in enumerate(zip(facts, claims), 1) if f != c)


def check(part, claims):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if 1 - (1 - r) * (1 + r + r * r) < 1 - part else (lo, r)
    a = [None] + [(1 - lo) * lo ** k for k in range(600)]    # L = 1
    facts = (a[4] / a[1], a[14] / a[2], sum(a[7:10]) / sum(a[4:7]), sum(a[7:13]), sum(a[10:]))
    return tuple(i for i, (f, c) in enumerate(zip(facts, claims), 1) if abs(f - c) > 1e-9)
