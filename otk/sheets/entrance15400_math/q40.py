"""ข้อ 40 — det A = 1, so A⁻¹ = [[5, −7], [−2, 3]] and x² − 8x + 1 = 0.

``check`` puts the options into det(A⁻¹ − xI)."""
from math import sqrt

PARAMS = {'d': 5}                               # A = [[3, 7], [2, d]]
ANSWER = '3'
VARIANTS = [{'d': 6}]
_O = ((1 / 3,), (1 / 5,), (4 - sqrt(15), 4 + sqrt(15)), (-sqrt(60), sqrt(60)))


def solve(d=5):
    k = 3 * d - 14
    s, p = (3 + d) / k, 1 / k                   # x² − sx + p = 0
    q = s * s - 4 * p
    r = [(s - sqrt(q)) / 2, (s + sqrt(q)) / 2] if q > 0 else []
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if len(o) == len(r) and all(abs(a - b) < 1e-9 for a, b in zip(o, r))) or 'ไม่มี'


def check(d=5):
    k = 3 * d - 14
    a, b, c, e = d / k, -7 / k, -2 / k, 3 / k
    if abs(3 * a + 7 * c - 1) + abs(3 * b + 7 * e) > 1e-9:
        return None
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(abs((a - x) * (e - x) - b * c) < 1e-9 for x in o)) or 'ไม่มี'
