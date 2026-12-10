"""ข้อ 29 — a 7-bit barcode made of 2 black and 2 white bars (alternating): 4 widths ≥ 1 summing to 7, in either colour order, 2·C(6, 3) = 40.

The answer is the count. ``check`` lists all 7-bit strings with exactly two runs of each colour.
"""

from itertools import groupby, product
from math import comb

PARAMS = {"n": 7, "bars": 2}
ANSWER = 40
VARIANTS = [{"n": 6}, {"n": 10}, {"n": 9, "bars": 3}]
NOTE = "Either colour may come first, as the stem does not say; with black first the count would be 20."


def solve(n=7, bars=2):
    return 2 * comb(n - 1, 2 * bars - 1)


def check(n=7, bars=2):
    out = 0
    for b in product("01", repeat=n):
        runs = [k for k, _ in groupby(b)]
        out += runs.count("1") == bars and runs.count("0") == bars
    return out
