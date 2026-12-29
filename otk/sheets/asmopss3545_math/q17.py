"""ข้อ 17 — The third hit comes on the fifth shot: C(4, 2)·0.6³·0.4² = 0.20736, and 4 + 0 + 49 + 9 + 36 = 98.

``check`` goes through all 32 rows of five shots."""
from itertools import product
from math import comb

PARAMS = {'p': 60}
ANSWER = 98
VARIANTS = [{'p': 50}]


def solve(p=60):
    v = comb(4, 2) * p ** 3 * (100 - p) ** 2    # out of 100⁵
    return sum(int(c) ** 2 for c in f'{v // 10 ** 5:05d}')


def check(p=60):
    total = 0
    for shots in product((0, 1), repeat=5):
        if sum(shots) == 3 and shots[-1]:
            w = 1
            for s in shots:
                w *= p if s else 100 - p
            total += w
    assert total % 10 ** 5 == 0
    total, out = total // 10 ** 5, 0
    for _ in range(5):
        total, d = divmod(total, 10)
        out += d * d
    return out
