"""ข้อ 1.1 — φ(2⁵ − 5²) = φ(7) = 6 (ssru72749 ข้อ 11 shape: φ by formula and by counting)."""

from math import gcd

PARAMS = {"a": 2, "b": 5}
ANSWER = 6
VARIANTS = [{"a": 3, "b": 2}, {"a": 2, "b": 3}, {"a": 4, "b": 3}]


def _n(a, b):
    return abs(a ** b - b ** a)


def solve(a=2, b=5):
    n, out, p = _n(a, b), _n(a, b), 2
    m = n
    while p * p <= m:
        if m % p == 0:
            out -= out // p
            while m % p == 0:
                m //= p
        p += 1
    return out - out // m if m > 1 else out


def check(a=2, b=5):
    n = _n(a, b)
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)
