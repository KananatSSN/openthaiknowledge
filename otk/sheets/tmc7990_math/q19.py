"""ข้อ 19 — I, T, M, C leave 0, 1, 3, 2 when divided by 4, so 2I + 5T + 6M + 5C leaves 33 → 1 and the unit is 3.

``check`` searches the numbers up to 12; k is the coefficient of I."""
from itertools import product

PARAMS = {'k': 5}
ANSWER = 3
VARIANTS = [{'k': 6}]


def solve(k=5):
    return (1, 3, 9, 7)[(2 * 0 + 5 * 1 + 6 * 3 + k * 2) % 4]


def check(k=5):
    def f(n):
        return pow(3, n, 10)
    values = {f(2 * i + 5 * t + 6 * m + k * c) for i, t, m, c in product(range(1, 13), repeat=4) if f(i) < f(t) < f(m) < f(c)}
    return values.pop() if len(values) == 1 else 'ขึ้นกับค่า'
