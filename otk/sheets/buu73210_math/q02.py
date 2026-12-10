"""ข้อ 2 — ทีวี P = 5,480 บาท ลด 5%: P(1 − 0.05) = 5,206 บาท.

The answer is 5,206. ``check`` subtracts the discount amount."""


PARAMS = {"p": 5480.0, "d": 0.05}
ANSWER = 5206.0
VARIANTS = [{"p": 10000.0}, {"d": 0.2}, {"p": 799.0, "d": 0.15}]
TOL = 1e-6


def solve(p=5480.0, d=0.05):
    return p * (1 - d)


def check(p=5480.0, d=0.05):
    return p - sum(p / 100 * d for _ in range(100))
