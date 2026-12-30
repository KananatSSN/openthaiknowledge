"""ข้อ 19 — 2000(1 − 10⁻¹) = 1800.

``check`` multiplies hour by hour; t is the time."""
PARAMS = {'t': 100}
ANSWER = 1800
VARIANTS = [{'t': 200}]


def solve(t=100):
    return 2000 * (1 - 10 ** (-0.01 * t))


def check(t=100):
    left = 2000.0
    for _ in range(t):
        left *= 10 ** -0.01
    return round(2000 - left, 6)
