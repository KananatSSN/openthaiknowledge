"""ข้อ 20 — I, T, M, C leave 3, 2, 0, 1 when divided by 4, so 2I + 5T + 6M + 5C leaves 21 → 1 and the unit is 8.

``check`` searches the numbers up to 12; k is the coefficient of C."""
from itertools import product

PARAMS = {'k': 5}
ANSWER = 8
VARIANTS = [{'k': 6}]


def solve(k=5):
    return (6, 8, 4, 2)[(2 * 3 + 5 * 2 + 6 * 0 + k * 1) % 4]


def check(k=5):
    f = [pow(8, n, 10) for n in range(400)]
    values = {f[2 * i + 5 * t + 6 * m + k * c] for i, t, m, c in product(range(1, 13), repeat=4) if f[i] < f[t] < f[m] < f[c]}
    return values.pop() if len(values) == 1 else 'ขึ้นกับค่า'

