"""ข้อ 14.2 — 19⁻¹ in Z₂₅*: 25(−3) + 19(4) = 1, so 19⁻¹ = 4.

The answer is the inverse. ``solve`` uses the extended Euclidean algorithm; ``check`` searches.
"""

PARAMS = {"a": 19, "n": 25}
ANSWER = 4
VARIANTS = [{"a": 7}, {"a": 3, "n": 10}, {"a": 5, "n": 12}]


def solve(a=19, n=25):
    r0, r1, s0, s1 = n, a % n, 0, 1
    while r1:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return s0 % n


def check(a=19, n=25):
    return next(x for x in range(n) if a * x % n == 1)
