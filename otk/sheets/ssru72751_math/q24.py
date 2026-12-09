"""ข้อ 10 — Z₄ × Z₁₅/⟨(2, 3)⟩: ∘((2, 3)) = lcm(2, 5) = 10, so the quotient has 60/10 = 6 elements; it is cyclic (≅ Z₆) with φ(6) = 2
generators, ⟨(2, 3)⟩ + (1, 1) and ⟨(2, 3)⟩ + (1, 5).

The answer is (order, number of generators). ``check`` forms the cosets and tests each for generating the quotient.
"""

from math import gcd, lcm

PARAMS = {"m": 4, "n": 15, "g": (2, 3)}
ANSWER = (6, 2)
VARIANTS = [{"g": (1, 0)}, {"g": (0, 5)}, {"m": 6, "n": 10, "g": (2, 2)}]


def solve(m=4, n=15, g=(2, 3)):
    o = lcm(m // gcd(g[0], m), n // gcd(g[1], n))
    q = m * n // o
    # the quotient Z_m × Z_n/⟨g⟩ is cyclic when some coset has order q; count generators by brute force over cosets' orders
    from itertools import product
    gens = 0
    for x, y in product(range(m), range(n)):
        k = 1
        while True:
            a, b = k * x % m, k * y % n
            if any((a - t * g[0]) % m == 0 and (b - t * g[1]) % n == 0 for t in range(o)):
                break
            k += 1
        gens += k == q
    return (q, gens // o)


def check(m=4, n=15, g=(2, 3)):
    H = set()
    a, b = 0, 0
    while (a, b) not in H:
        H.add((a, b))
        a, b = (a + g[0]) % m, (b + g[1]) % n

    def coset(x, y):
        return frozenset(((x + h[0]) % m, (y + h[1]) % n) for h in H)

    cosets = {coset(x, y) for x in range(m) for y in range(n)}
    gens = 0
    for C in cosets:
        x, y = min(C)
        if len({coset(k * x, k * y) for k in range(len(cosets))}) == len(cosets):
            gens += 1
    return (len(cosets), gens)
