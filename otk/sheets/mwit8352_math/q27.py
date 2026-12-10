"""ข้อ 28 — 8-bit barcodes ending in 01 with at least two 1s: the first 6 bits need at least one 1, 2⁶ − 1 = 63.

The answer is the count. ``check`` lists all 8-bit strings.
"""

from itertools import product

PARAMS = {"n": 8, "end": "01", "least": 2}
ANSWER = 63
VARIANTS = [{"n": 6}, {"end": "11"}, {"least": 3}]


def solve(n=8, end="01", least=2):
    from math import comb
    free, have = n - len(end), end.count("1")
    return sum(comb(free, k) for k in range(max(0, least - have), free + 1))


def check(n=8, end="01", least=2):
    return sum(1 for b in product("01", repeat=n) if "".join(b).endswith(end) and b.count("1") >= least)
