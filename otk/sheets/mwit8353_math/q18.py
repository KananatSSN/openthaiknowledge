"""ข้อ 18 — fill an m × n grid with 2 or −2 so every row and column has a positive product: the top-left (m − 1) × (n − 1) block is free and the
rest is forced, 2^((m − 1)(n − 1)) = 16 for 3 × 3.

The answer is the count. ``check`` tries every sign pattern.
"""

from itertools import product

PARAMS = {"m": 3, "n": 3}
ANSWER = 16
VARIANTS = [{"m": 2, "n": 2}, {"m": 2, "n": 4}, {"m": 3, "n": 4}]


def solve(m=3, n=3):
    return 2 ** ((m - 1) * (n - 1))


def check(m=3, n=3):
    out = 0
    for g in product((2, -2), repeat=m * n):
        rows = all(_prod(g[i * n:(i + 1) * n]) > 0 for i in range(m))
        cols = all(_prod(g[j::n]) > 0 for j in range(n))
        out += rows and cols
    return out


def _prod(v):
    p = 1
    for x in v:
        p *= x
    return p
