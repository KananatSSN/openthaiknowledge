"""ข้อ 8.1 — Z₂ × Z₂₅ is cyclic since gcd(2, 25) = 1: (1, 1) has order 50.

The answer is the verdict. ``check`` looks for an element of order mn.
"""

from math import gcd

from ._zz import orbit

PARAMS = {"m": 2, "n": 25}
ANSWER = "cyclic"
VARIANTS = [{"m": 4, "n": 6}, {"m": 3, "n": 9}, {"m": 5, "n": 8}]


def solve(m=2, n=25):
    return "cyclic" if gcd(m, n) == 1 else "not cyclic"


def check(m=2, n=25):
    return "cyclic" if any(len(orbit(x, y, m, n)) == m * n for x in range(m) for y in range(n)) else "not cyclic"
