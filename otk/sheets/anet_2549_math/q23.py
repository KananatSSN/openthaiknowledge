"""ข้อ 23 — 48.5 has 26 + 10·(8/10) = 34 people below it and the median 20: 14 of 40, 35%.

``age`` is the 48.5. ``check`` finds the median and adds up the parts of the classes between."""
from fractions import Fraction

PARAMS = {'age': Fraction(97, 2)}
ANSWER = 35
VARIANTS = [{'age': Fraction(111, 2)}, {'age': Fraction(81, 2)}, {'age': Fraction(91, 2)}]
CUMULATIVE = (0, 6, 14, 26, 36, 40)


def solve(age):
    k, part = divmod(age - Fraction(21, 2), 10)
    k = int(k)
    return 100 * abs(CUMULATIVE[k] + (CUMULATIVE[k + 1] - CUMULATIVE[k]) * part / 10 - 20) / 40


def check(age):
    people = lambda a, b: sum((q - p) * max(0, min(b, 20.5 + 10 * i) - max(a, 10.5 + 10 * i)) / 10
                              for i, (p, q) in enumerate(zip(CUMULATIVE, CUMULATIVE[1:])))
    lo, hi = 10.5, 60.5
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if people(10.5, m) < 20 else (lo, m)
    return 100 * people(lo, float(age)) / 40
