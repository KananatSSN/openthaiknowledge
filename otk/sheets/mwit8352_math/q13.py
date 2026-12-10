"""ข้อ 13 — savings : spending = 4 : 6 (10 parts); the savings then fall by 3/5 of themselves, 4 → 1.6 parts, so the ratio is 1.6 : 8.4 = 4 : 21
= 4 : (6 + k), k = 15 (printed option 3).

The answer is k. ``solve`` uses the parts; ``check`` bisects on k.
"""

from fractions import Fraction

PARAMS = {"s": 4, "e": 6, "f": Fraction(3, 5)}
ANSWER = 15
VARIANTS = [{"f": Fraction(1, 2)}, {"s": 3, "e": 7}, {"f": Fraction(1, 4)}]
NOTE = ("'ลดลง 3/5 เท่า' is read as 'falls by 3/5 of itself' (the printed option 3); read as 'becomes 3/5 of itself' it would give "
        "k = 20/3, not among the options.")


def solve(s=4, e=6, f=Fraction(3, 5)):
    s2 = s * (1 - f)
    k = Fraction(s) * (s + e - s2) / s2 - e
    return int(k) if k.denominator == 1 else float(k)


def check(s=4, e=6, f=Fraction(3, 5)):
    s2 = float(s * (1 - f))
    lo, hi = 0.0, 1e4
    for _ in range(200):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if s / (e + k) > s2 / (s + e - s2) else (lo, k)
    k = (lo + hi) / 2
    return round(k) if abs(k - round(k)) < 1e-9 else float(Fraction(k).limit_denominator(1000))
