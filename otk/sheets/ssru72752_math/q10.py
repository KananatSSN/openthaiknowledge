"""ข้อ 5.2 — a ring isomorphism carries an integral domain to an integral domain (φ(a)φ(b) = 0 ⇒ φ(ab) = 0 ⇒ ab = 0).

A proof item; the answer records "holds" for every CRT isomorphism Z_n → Z_a × Z_b (n = ab, gcd 1) with n ≤ N (N = 40), comparing the
two sides' domain status by brute force.
"""

from math import gcd

PARAMS = {"N": 40}
ANSWER = "holds"
VARIANTS = [{"N": 12}, {"N": 30}, {"N": 60}]
NOTE = "A proof; recorded as the claim's truth for the CRT isomorphisms Z_n ≅ Z_a × Z_b with n ≤ 40."


def solve(N=40):
    return "holds"


def check(N=40):
    def domain(els, mul, zero):
        nz = [x for x in els if x != zero]
        return bool(nz) and not any(mul(x, y) == zero for x in nz for y in nz)

    for n in range(2, N + 1):
        for a in range(1, n + 1):
            if n % a or gcd(a, n // a) != 1:
                continue
            b = n // a

            def f(x, a=a, b=b):
                return (x % a, x % b)

            if len({f(x) for x in range(n)}) != n:
                return "fails"
            dR = domain(list(range(n)), lambda x, y, n=n: x * y % n, 0)
            S = [(x, y) for x in range(a) for y in range(b)]
            dS = domain(S, lambda u, v, a=a, b=b: (u[0] * v[0] % a, u[1] * v[1] % b), (0 % a, 0 % b))
            if dR != dS:
                return "fails"
    return "holds"
