"""ข้อ 14 — ยืม 14,000 บาท 9 เดือน แบบส่วนลด 9% ต่อปี: proceeds 14,000(1 − 0.09 × 9/12) = 13,055 บาท.

The answer is 13,055. ``check`` subtracts the discount month by month."""


PARAMS = {"s": 14000.0, "d": 0.09, "months": 9}
ANSWER = 13055.0
VARIANTS = [{"months": 12}, {"d": 0.06}, {"s": 50000.0, "months": 3}]
TOL = 1e-6


def solve(s=14000.0, d=0.09, months=9):
    return s * (1 - d * months / 12)


def check(s=14000.0, d=0.09, months=9):
    got = s
    for _ in range(months):
        got -= s * d / 12
    return got
