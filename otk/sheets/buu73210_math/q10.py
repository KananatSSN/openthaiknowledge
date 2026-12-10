"""ข้อ 10 — กู้ 25,000 บาท 6% ต่อปี เสียดอกเบี้ย 1,500 บาท: t = 1,500/(25,000 × 0.06) = 1 ปี.

The answer is t in years. ``check`` finds t by bisection."""

from ._money import bisect

PARAMS = {"p": 25000.0, "r": 0.06, "i": 1500.0}
ANSWER = 1.0
VARIANTS = [{"i": 750.0}, {"r": 0.04}, {"p": 10000.0, "i": 2400.0}]
TOL = 1e-6


def solve(p=25000.0, r=0.06, i=1500.0):
    return i / (p * r)


def check(p=25000.0, r=0.06, i=1500.0):
    return bisect(lambda t: p * r * t - i, 0.0, 100.0)
