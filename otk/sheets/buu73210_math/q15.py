"""ข้อ 15 — ฝาก 30,000 บาท 18 ปี 2% ต่อปี ทบต้นรายไตรมาส: 30,000(1.005)⁷² = 42,961.33 บาท.

The answer is that sum, rounded to satang. ``check`` compounds quarter by quarter (``_money.grow``)."""

from ._money import grow

PARAMS = {"p": 30000.0, "r": 0.02, "years": 18, "m": 4}
ANSWER = 42961.33
VARIANTS = [{"years": 5}, {"m": 12}, {"p": 1000.0, "r": 0.05, "m": 1}]
TOL = 1e-9


def solve(p=30000.0, r=0.02, years=18, m=4):
    return round(p * (1 + r / m) ** (m * years), 2)


def check(p=30000.0, r=0.02, years=18, m=4):
    return round(grow(p, r / m, m * years), 2)
