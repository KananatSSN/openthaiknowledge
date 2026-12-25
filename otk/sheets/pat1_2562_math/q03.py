"""ข้อ 3 — |x² − 2x| − x ≤ 4 holds for the whole numbers −1, 0, …, 4: six of them, so the power set has 64 members.

The inequality is |x² − kx| − x ≤ m. ``solve`` uses the ends x² − (k + 1)x − m ≤ 0 and drops any value between 0 and k
that fails; ``check`` tests whole numbers one by one."""
import math

PARAMS = {'k': 2, 'm': 4}
ANSWER = 64
VARIANTS = [{'m': 10}, {'k': 5, 'm': 3}, {'k': 6, 'm': 7}, {'k': 3, 'm': 0}]


def solve(k, m):
    r = math.sqrt((k + 1) ** 2 + 4 * m)
    n = math.floor((k + 1 + r) / 2) - math.ceil((k + 1 - r) / 2) + 1
    d = (k - 1) ** 2 - 4 * m                             # x² − (k − 1)x + m < 0 fails between its roots
    if d > 0:
        lo, hi = (k - 1 - math.sqrt(d)) / 2, (k - 1 + math.sqrt(d)) / 2
        n -= max(0, math.ceil(hi) - math.floor(lo) - 1)
    return 2 ** n


def check(k, m):
    return 2 ** sum(1 for x in range(-200, 201) if abs(x * x - k * x) - x <= m)
