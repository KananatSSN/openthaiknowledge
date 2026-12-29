"""ข้อ 45 — Σx = 8, so the sum is least at a = 8/3, not 3. The second set is 3, 7, …, 43 with the mean 23.

``check`` compares values of a, and adds the numbers."""
from fractions import Fraction as F

PARAMS = {'d': 7}                               # Σ(x − y)
ANSWER = '(2)'
VARIANTS = [{'d': 9}]


def solve(d=7):
    return '(1), (2)' if F(9 + d, 6) == 3 else '(2)'


def check(d=7):
    s = F(9 + d, 2)                             # Σx
    one = True
    for x in ((s, 0, 0), (s - 3, 1, 2)):
        best = min((sum((v - F(a, 12)) ** 2 for v in x), F(a, 12)) for a in range(-60, 121))
        one = one and best[1] == 3
    v = list(range(3, 44, 4))
    return ', '.join(f'({i})' for i, t in enumerate((one, v[-1] == 43 and sum(v) == 23 * len(v)), 1) if t)
