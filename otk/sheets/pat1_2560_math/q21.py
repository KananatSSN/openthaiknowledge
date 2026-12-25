"""ข้อ 21 — 32x − 16x² ≥ 0 gives A = [0, 2]; the greatest value of √(16 − 16(x − 1)²) is 4, B = [0, 4]; B − A = (2, 4].

y = √(px − qx²). The answer is the two ends. ``check`` scans the domain and the heights reached."""
import math

PARAMS = {'p': 32, 'q': 16}
ANSWER = (2, 4)
TOL = 1e-6
VARIANTS = [{'p': 50, 'q': 25}, {'p': 18, 'q': 9}, {'p': 16}]


def solve(p, q):
    return p / q, p / (2 * math.sqrt(q))


def check(p, q):
    n = 10 ** 5
    xs = [k * 10 / n for k in range(n + 1)]
    inside = [x for x in xs if p * x - q * x * x >= -1e-9]
    top = max(math.sqrt(max(0, p * x - q * x * x)) for x in inside)
    return (max(inside), top) if top > max(inside) else None
