"""ข้อ 27 — rational roots need n² − 4p²⁰q²⁴ = m², i.e. n = d + e with de = p²⁰q²⁴; that square has 21·25 = 525 divisors, giving
(525 + 1)/2 = 263 values of n.

The answer is |A| for exponents (u, w). ``check`` uses p = 2, q = 3, lists n = d + N/d and tests the discriminant."""

PARAMS = {'u': 20, 'w': 24}
ANSWER = 263
VARIANTS = [{'u': 2, 'w': 4}, {'u': 6, 'w': 2}, {'u': 3, 'w': 5}]
NOTE = 'n² − m² = 4N forces n and m even; the count does not depend on which primes p and q are.'


def solve(u=20, w=24):
    d = (u + 1) * (w + 1)
    return (d + 1) // 2 if u % 2 == 0 and w % 2 == 0 else d // 2


def check(u=20, w=24):
    import math
    out = set()
    for p, q in ((2, 3), (3, 5)):
        N = p ** u * q ** w
        ns = set()
        for i in range(u + 1):
            for j in range(w + 1):
                d = p ** i * q ** j
                n = d + N // d
                disc = n * n - 4 * p ** u * q ** w
                if disc >= 0 and math.isqrt(disc) ** 2 == disc:
                    ns.add(n)
        out.add(len(ns))
    assert len(out) == 1
    return out.pop()
