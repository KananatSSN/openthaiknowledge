"""ข้อ 8 — Z₅ × Z_n ≅ Z_{3n+10} needs 5n = 3n + 10, so n = 5; but Z₅ × Z₅ is not cyclic: no such n.

The answer is n, or "none". ``solve`` uses the order and the cyclic criterion gcd(5, n) = 1; ``check`` searches n by brute force,
comparing orders and the largest element order.
"""

from math import gcd, lcm

PARAMS = {"a": 3, "b": 10}
ANSWER = "none"
VARIANTS = [{"a": 2, "b": 6}, {"a": 4, "b": 5}, {"a": 1, "b": 8}]
NOTE = "The key prints n = 5, but Z₅ × Z₅ is not isomorphic to Z₂₅ (not cyclic); recorded as no such n."


def solve(a=3, b=10):
    if (5 - a) <= 0 or b % (5 - a):
        return "none"
    n = b // (5 - a)
    return n if gcd(5, n) == 1 else "none"


def check(a=3, b=10):
    for n in range(1, 60):
        if 5 * n == a * n + b:
            top = max(lcm(5 // gcd(x, 5), n // gcd(y, n)) for x in range(5) for y in range(n))
            return n if top == 5 * n else "none"
    return "none"
