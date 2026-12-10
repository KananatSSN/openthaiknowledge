"""ข้อ 1.15 — a² − 4a + 2 = (a − 2)² − 2 = 5 − 2 = 3 for a = 2 − √5.

Generalised to a = p − √q and a² − 2pa + c: the value is q − p² + c. ``check`` evaluates in floats."""

PARAMS = {'p': 2, 'q': 5, 'c': 2}
ANSWER = 3
VARIANTS = [{'q': 7}, {'p': 3, 'c': 6}, {'q': 11, 'c': -1}]
TOL = 1e-9


def solve(p=2, q=5, c=2):
    return q - p * p + c


def check(p=2, q=5, c=2):
    import math
    a = p - math.sqrt(q)
    v = a * a - 2 * p * a + c
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
