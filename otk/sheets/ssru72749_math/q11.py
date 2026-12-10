"""ข้อ 11 — φ(23·φ(32)) = φ(23·16) = φ(368) = 368·(1/2)·(22/23) = 176.

The answer is the value. ``solve`` uses the product formula; ``check`` counts coprime residues.
"""

from math import gcd

PARAMS = {"a": 23, "b": 32}
ANSWER = 176
VARIANTS = [{"a": 3, "b": 9}, {"a": 5, "b": 7}, {"a": 11, "b": 12}]


def _phi(n):
    out, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            out -= out // p
            while m % p == 0:
                m //= p
        p += 1
    return out - out // m if m > 1 else out


def solve(a=23, b=32):
    return _phi(a * _phi(b))


def check(a=23, b=32):
    def phi(n):
        return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

    return phi(a * phi(b))
