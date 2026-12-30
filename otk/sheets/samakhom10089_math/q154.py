"""ข้อ 154 — The area 2x(3 − x²/2) = 6x − x³ is largest at x = √2: 4√2.

``check`` scans the half-width; h is the height of the line."""
PARAMS = {'h': 3}
ANSWER = 4 * 2 ** 0.5
VARIANTS = [{'h': 6}]
TOL = 1e-6


def solve(h=3):
    x = (2 * h / 3) ** 0.5
    return 2 * h * x - x ** 3


def check(h=3):
    n = 20000
    top = (2 * h) ** 0.5
    return max(2 * x * (h - x * x / 2) for x in (top * k / n for k in range(n + 1)))
