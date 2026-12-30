"""ข้อ 28 — I, T, M, C leave 3, 2, 0, 1 when divided by 4; the four sums leave 1, 3, 0, 2 and give 8, 2, 6, 4: 16 + 10 + 36 + 20 = 82.

``check`` searches the numbers up to 8; k is the last coefficient."""
from itertools import product

PARAMS = {'k': 5}
ANSWER = 82
VARIANTS = [{'k': 7}]


def solve(k=5):
    i, t, m, c = 3, 2, 0, 1
    f = (6, 8, 4, 2)
    return 2 * f[(i + t + m) % 4] + 5 * f[(t + m + c) % 4] + 6 * f[(m + c + i) % 4] + k * f[(c + i + t) % 4]


def check(k=5):
    f = [pow(8, n, 10) for n in range(30)]
    values = {2 * f[i + t + m] + 5 * f[t + m + c] + 6 * f[m + c + i] + k * f[c + i + t]
              for i, t, m, c in product(range(1, 9), repeat=4) if f[i] < f[t] < f[m] < f[c]}
    assert len(values) == 1
    return values.pop()

