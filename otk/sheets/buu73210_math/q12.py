"""ข้อ 12 — คืน 1,200 บาท หลัง 80 วัน ดอกเบี้ยแท้จริง (ปี 365 วัน) 4% ต่อปี: P = 1,200/(1 + 0.04 × 80/365) = 1,189.57 บาท.

The answer is P rounded to satang. ``check`` finds P by bisection."""

from ._money import bisect

PARAMS = {"s": 1200.0, "days": 80, "r": 0.04}
ANSWER = 1189.57
VARIANTS = [{"days": 365}, {"r": 0.1}, {"s": 5000.0, "days": 146}]
TOL = 1e-9


def solve(s=1200.0, days=80, r=0.04):
    return round(s / (1 + r * days / 365), 2)


def check(s=1200.0, days=80, r=0.04):
    return round(bisect(lambda p: p * (1 + r * days / 365) - s, 0.0, s), 2)
