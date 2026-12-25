"""ข้อ 30 — f(0) = 15000 + Σ (3n + 2) for n = −100, …, −1 = 15000 − 15150 + 200 = 50.

``m`` and ``value`` are the 100 and 15000. ``check`` steps up one at a time."""
PARAMS = {'m': 100, 'value': 15000}
ANSWER = 50
VARIANTS = [{'m': 10}, {'m': 1, 'value': 0}, {'m': 40, 'value': 2500}]


def solve(m, value):
    return value - 3 * m * (m + 1) // 2 + 2 * m


def check(m, value):
    for n in range(-m, 0):
        value += 3 * n + 2
    return value
