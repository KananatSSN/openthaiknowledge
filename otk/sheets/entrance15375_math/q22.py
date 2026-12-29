"""ข้อ 22 — 0 < |x − 2| − 2 ≤ 1 gives S = [−1, 0) ∪ (4, 5]; a = −1, b = 5 and 6a + b = −1 is in S.

The answer lists the choices that are in S. ``check`` tests the inequality as printed."""
from math import log

PARAMS = {'c': 2, 'w': 2}
ANSWER = '2'
VARIANTS = [{'c': 3}, {'w': 3}]


def solve(c=2, w=2):
    a, b = c - w - 1, c + w + 1
    return ', '.join(str(i) for i, m in enumerate((1, 6, 2, 5), 1)
                     if a <= m * a + b < c - w or c + w < m * a + b <= b) or 'ไม่มี'


def check(c=2, w=2):
    def fits(x):
        inner = abs(x - c) - w
        return inner > 0 and log(inner) / log(0.5) >= 0
    S = [x / 4 for x in range(-80, 81) if fits(x / 4)]
    return ', '.join(str(i) for i, m in enumerate((1, 6, 2, 5), 1) if fits(m * S[0] + S[-1])) or 'ไม่มี'
