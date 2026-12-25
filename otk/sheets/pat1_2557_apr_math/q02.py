"""ข้อ 2 — ก: −5x + 4 < 6x + 5 and 2x² + x + 9 > 0 hold for x > 0, so it is true. ข: for x ≥ 1, (x − 1)(x + 1 − 2) ≥ 0, and for
x < 1 the right side is negative, so the proposition is true, not false. Only ก.

ก is about |x² − px + 4| and ข about m(x − 1). ``check`` samples positive numbers."""
import math

PARAMS = {'p': 5, 'm': 2}
ANSWER = 'ก'
VARIANTS = [{'m': 3}, {'p': 20}, {'p': 20, 'm': 5}]


def solve(p, m):
    first = p < 6 + 6 * math.sqrt(2)                     # 2x² + (6 − p)x + 9 > 0 for all x > 0
    return ('ก' if first else '') + ('ข' if m > 2 else '') or 'ไม่มี'


def check(p, m):
    xs = [k / 100 for k in range(1, 5001)]
    first = all(abs(x * x - p * x + 4) < x * x + 6 * x + 5 for x in xs)
    second = all(abs(x * x - 1) >= m * (x - 1) - 1e-12 for x in xs)
    return ('ก' if first else '') + ('ข' if not second else '') or 'ไม่มี'
