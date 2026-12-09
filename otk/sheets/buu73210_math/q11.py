"""ข้อ 11 — ผ่อน 51,000 บาท ดอกเบี้ยเชิงเดียว (อัตราราบ) 12% ต่อปี 2 ปี ชำระรายเดือน: (51,000 + 51,000 × 0.12 × 2)/24 = 2,635 บาท.

The answer is 2,635. ``check`` adds the flat interest month by month and splits the total."""


PARAMS = {"p": 51000.0, "r": 0.12, "years": 2}
ANSWER = 2635.0
VARIANTS = [{"years": 3}, {"r": 0.1}, {"p": 36000.0, "years": 1}]
TOL = 1e-6


def solve(p=51000.0, r=0.12, years=2):
    return p * (1 + r * years) / (12 * years)


def check(p=51000.0, r=0.12, years=2):
    total = p + sum(p * r / 12 for _ in range(12 * years))
    return total / (12 * years)
