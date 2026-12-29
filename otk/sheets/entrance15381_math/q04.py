"""ข้อ 4 — 2x + 1 = 10(0.301 + 0.477) = 7.78.

``check`` goes the other way, from x back to the power."""
PARAMS = {'power': 10}
ANSWER = 3.39
VARIANTS = [{'power': 5}, {'power': 20}]


def solve(power=10):
    return round((power * (0.301 + 0.477) - 1) / 2, 6)


def check(power=10):
    return next(k / 10000 for k in range(0, 200000) if abs(2 * k / 10000 + 1 - power * 301 / 1000 - power * 477 / 1000) < 1e-9)
