"""ข้อ 8 — ได้คืน 44,824 บาท หลัง 4 เดือน ดอกเบี้ยเชิงเดียว 12% ต่อปี: P = 44,824/(1 + 0.12 × 4/12) = 43,100 บาท.

The answer is 43,100. ``check`` finds P by bisection."""

from ._money import bisect

PARAMS = {"s": 44824.0, "r": 0.12, "months": 4}
ANSWER = 43100.0
VARIANTS = [{"months": 12}, {"r": 0.06}, {"s": 10000.0, "months": 9}]
TOL = 1e-6


def solve(s=44824.0, r=0.12, months=4):
    return s / (1 + r * months / 12)


def check(s=44824.0, r=0.12, months=4):
    return bisect(lambda p: p + p * r * months / 12 - s, 0.0, s)
