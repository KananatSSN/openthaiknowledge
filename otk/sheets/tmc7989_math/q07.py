"""ข้อ 7 — The units of 7ⁿ are 1 < 3 < 7 < 9, so 2 + 15 + 42 + 45 = 104.

``check`` searches I, T, M, C; b is the base 7."""
from itertools import product

PARAMS = {'b': 7}
ANSWER = 104
VARIANTS = [{'b': 2}]


def solve(b=7):
    u = sorted({b ** n % 10 for n in range(1, 5)})
    return sum(c * v for c, v in zip((2, 5, 6, 5), u))


def check(b=7):
    f = [None] + [int(str(b ** n)[-1]) for n in range(1, 9)]
    values = {2 * f[i] + 5 * f[t] + 6 * f[m] + 5 * f[c] for i, t, m, c in product(range(1, 9), repeat=4) if f[i] < f[t] < f[m] < f[c]}
    assert len(values) == 1
    return values.pop()

