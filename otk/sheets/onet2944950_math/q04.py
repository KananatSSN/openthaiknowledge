"""ข้อ 4 — f = 2(x − 1)² + 1 = 2x² − 4x + 3, so a + b = −1.

``check`` tries whole numbers; y is the lowest value."""
PARAMS = {'y': 1}
ANSWER = -1
VARIANTS = [{'y': 5}]


def solve(y=1):
    return -4 + 2 + y


def check(y=1):
    return next(a + b for a in range(-20, 21) for b in range(-20, 21) if 2 + a + b == y and all(2 * x * x + a * x + b > y for x in (0, 2, 0.9, 1.1)))

