"""ข้อ 13 — 2ˣ = 9 at A, so b = −(log₃ 2)(log₂ 9) = −2.

``check`` finds A by halving."""
from math import log

PARAMS = {'c': 45}
ANSWER = -2
VARIANTS = [{'c': 77}, {'c': 621}]


def solve(c=45):
    return -log(2 + (4 + c) ** 0.5) / log(3)


def check(c=45):
    lo, hi = 0.0, 20.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 4 ** x - 4 * 2 ** x - c < 0 else (lo, x)
    return 0 - log(2) / log(3) * lo
