"""ข้อ 15 — With 2x = 3y = 4z = k: 9/k = 4, k = 9/4, and 4x + 9y + 16z = 9k = 81/4, whose root is 4.5.

The sum of reciprocals is ``s``. ``check`` bisects on x."""

PARAMS = {'s': 4}
ANSWER = 4.5
VARIANTS = [{'s': 1}, {'s': 9}, {'s': 2}]


def solve(s=4):
    k = 9 / s
    return (9 * k) ** 0.5


def check(s=4):
    lo, hi = 1e-6, 1e3
    for _ in range(200):
        x = (lo + hi) / 2
        y, z = 2 * x / 3, x / 2
        lo, hi = (x, hi) if 1 / x + 1 / y + 1 / z > s else (lo, x)
    return (4 * x + 9 * y + 16 * z) ** 0.5
