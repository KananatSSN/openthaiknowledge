"""ข้อ 28 — Each time exactly one number leads to B: 5 · 5 · 1 = 25.

``check`` plays all the throws; n is the number of throws."""
from itertools import product

PARAMS = {'n': 3}
ANSWER = 25
VARIANTS = [{'n': 4}]


def solve(n=3):
    return 5 ** (n - 1)


def check(n=3):
    good = 0
    for t in product(range(1, 7), repeat=n):
        at, ends = -3, []                    # 0 is B, and the ring has six places
        for d in t:
            at += d
            if at > 0:
                at %= 6
            ends.append(at == 0)
        good += ends[-1] and not any(ends[:-1])
    return good

