"""ข้อ 2 — a + b = 20, ab = −26: the expression is (a³ − b³ − (a − b))/(a − b) = a² + ab + b² − 1 = (a + b)² − ab − 1 = 425.

The answer is the value for x² − px + r = 0 (p = 20, r = −26). ``check`` takes the roots numerically."""

PARAMS = {'p': 20, 'r': -26}
ANSWER = 425
VARIANTS = [{'p': 5}, {'r': -3}, {'p': -7, 'r': 2}]
TOL = 1e-6


def solve(p=20, r=-26):
    return p * p - r - 1


def check(p=20, r=-26):
    import math
    d = math.sqrt(p * p - 4 * r)
    a, b = (p + d) / 2, (p - d) / 2
    v = (a ** 3 + b) / (a - b) + (b ** 3 + a) / (b - a)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
