"""ข้อ 39 — 2ⁿ = 256 gives n = 8; −(8 − k)/3 + 3k/2 = 1 gives k = 2 and C(8, 2) = 28.

``check`` adds up exponents in sixths over every choice of the factors."""
from math import comb

PARAMS = {'total': 256}
ANSWER = 28
VARIANTS = [{'total': 2 ** 19}]


def solve(total=256):
    n = total.bit_length() - 1
    k, r = divmod(6 + 2 * n, 11)
    assert r == 0
    return comb(n, k)


def check(total=256):
    row = {0: 1}
    while sum(row.values()) < total:
        new = {}
        for e, v in row.items():
            for step in (-2, 9):
                new[e + step] = new.get(e + step, 0) + v
        row = new
    return row[6]
