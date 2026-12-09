"""ข้อ 18 — ฝาก 100,000 บาท 3% ทบต้นครึ่งปี 3 ปี 1 เดือน, the odd month at simple 1% per year:
100,000(1.015)⁶(1 + 0.01/12) = 109,435.45 บาท.

The answer is that sum, rounded to satang. ``check`` compounds period by period, then adds the month's simple interest."""

from ._money import grow

PARAMS = {"p": 100000.0, "r": 0.03, "years": 3, "extra_months": 1, "simple": 0.01}
ANSWER = 109435.45
VARIANTS = [{"extra_months": 5}, {"simple": 0.02}, {"years": 1, "r": 0.04}]
TOL = 1e-9


def solve(p=100000.0, r=0.03, years=3, extra_months=1, simple=0.01):
    return round(p * (1 + r / 2) ** (2 * years) * (1 + simple * extra_months / 12), 2)


def check(p=100000.0, r=0.03, years=3, extra_months=1, simple=0.01):
    b = grow(p, r / 2, 2 * years)
    return round(b + sum(b * simple / 12 for _ in range(extra_months)), 2)
