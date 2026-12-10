"""ข้อ 7 — Z₂₅ × Z₆₈ is cyclic (gcd 1) of order 1700: φ(1700) = φ(5²)φ(2²)φ(17) = 20·2·16 = 640 generators.

The answer is the count. ``check`` counts the elements whose order (found by iterating) is mn.
"""

PARAMS = {"m": 25, "n": 68}
ANSWER = 640
VARIANTS = [{"m": 4, "n": 9}, {"m": 9, "n": 10}, {"m": 7, "n": 8}]


def solve(m=25, n=68):
    N, out, p = m * n, m * n, 2
    while p * p <= N:
        if N % p == 0:
            out -= out // p
            while N % p == 0:
                N //= p
        p += 1
    return out - out // N if N > 1 else out


def check(m=25, n=68):
    def order_mod(x, k):
        o, s = 1, x % k
        while s:
            s, o = (s + x) % k, o + 1
        return o

    from math import gcd
    om = [order_mod(x, m) for x in range(m)]
    on = [order_mod(y, n) for y in range(n)]
    return sum(1 for a in om for b in on if a * b // gcd(a, b) == m * n)
