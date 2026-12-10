"""ข้อ 10 — 7,200 is 40% of an 18,000 salary; the fund gets 2,800 now and 20,700 − 8,000 − 8,280 = 4,420 after the raise: 1,620 more.

The answer is the increase. ``check`` tries salaries."""

from fractions import Fraction

PARAMS = {'rent': 8000, 'pct': 40, 'personal': 7200, 'raise_': 15}
ANSWER = 1620
VARIANTS = [{'raise_': 10}, {'rent': 6000}, {'personal': 8000}]


def solve(rent=8000, pct=40, personal=7200, raise_=15):
    s = Fraction(personal * 100, pct)
    new = s * (100 + raise_) / 100
    v = (new - rent - new * pct / 100) - (s - rent - personal)
    return int(v) if v.denominator == 1 else float(v)


def check(rent=8000, pct=40, personal=7200, raise_=15):
    s = next(x for x in range(1, 10 ** 6) if x * pct == personal * 100)
    new = s * (1 + raise_ / 100)
    v = (new - rent - new * pct / 100) - (s - rent - s * pct / 100)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
