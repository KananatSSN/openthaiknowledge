"""ข้อ 14 — a = 6 and b = 9.

``check`` tests the pairs; m is the 8."""
from statistics import median

PARAMS = {'m': 8}
ANSWER = 15
VARIANTS = [{'m': 7}]


def solve(m=8):
    return 6 + 2 * m - 7


def check(m=8):
    out = {a + b for a in range(1, 60) for b in range(a + 1, 60) if median((3, 4, a, b, 7)) == 6 and median((7, a, b, 11)) == m}
    return out.pop() if len(out) == 1 else None

