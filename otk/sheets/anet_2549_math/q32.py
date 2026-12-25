"""ข้อ 32 — (1/a)/(1 − a/3) = 4/3 gives (2a − 3)² = 0, a = 1.5.

3 is ``r`` and the sum is 4/r, the case with one solution. ``check`` tries a in 12ths and adds the series."""
from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = Fraction(3, 2)
VARIANTS = [{'r': 2}, {'r': 5}, {'r': 10}]


def solve(r):
    return Fraction(r, 2)


def check(r):
    out = []
    for k in range(1 - 12 * r, 12 * r):
        if k:
            a = k / 12
            if abs(sum((a / r) ** n / a for n in range(4000)) - 4 / r) < 1e-9:
                out.append(Fraction(k, 12))
    return out[0] if len(out) == 1 else None
