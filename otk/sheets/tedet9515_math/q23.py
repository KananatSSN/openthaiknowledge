"""ข้อ 23 — a³ − 5³ = (a − 5)(a² + 5a + 25): 2018 seeds for each, 21 boxes.

``check`` divides the numbers; c is the 100."""
from math import ceil

PARAMS = {'c': 100}
ANSWER = 21
VARIANTS = [{'c': 50}]


def solve(c=100):
    return -(-(2023 - 5) // c)


def check(c=100):
    n, r = divmod(2023 ** 3 - 125, 2023 * 2028 + 25)
    return ceil(n / c) if r == 0 else None

