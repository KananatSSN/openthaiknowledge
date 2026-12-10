"""ข้อ 16 — ฝาก 50,000 บาท 2% ต่อปี ทบต้นครึ่งปี 22 ปี: 50,000(1.01)⁴⁴ = 77,465.88 บาท.

The answer is that sum, rounded to satang. ``check`` compounds half-year by half-year."""

from ._money import grow

PARAMS = {"p": 50000.0, "r": 0.02, "years": 22, "m": 2}
ANSWER = 77465.88
VARIANTS = [{"years": 10}, {"m": 4}, {"p": 20000.0, "r": 0.04}]
TOL = 1e-9


def solve(p=50000.0, r=0.02, years=22, m=2):
    return round(p * (1 + r / m) ** (m * years), 2)


def check(p=50000.0, r=0.02, years=22, m=2):
    return round(grow(p, r / m, m * years), 2)
