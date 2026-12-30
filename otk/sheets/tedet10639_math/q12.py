"""ข้อ 12 — The radius is 10, so BC² = 400 − 144.

``check`` tries whole sides; s is the 50 of 50π."""
PARAMS = {'s': 50}
ANSWER = 16
VARIANTS = [{'s': 21.125}]


def solve(s=50):
    return round((4 * 2 * s - 144) ** 0.5, 9)


def check(s=50):
    return next(b for b in range(1, 100) if abs((144 + b * b) / 8 - s) < 1e-9)

