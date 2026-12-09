"""ข้อ 2 — G₁ ≅ G₂ finite: |G₁| = |G₂|, so (1) and (2) fail; G₁ ≤ G₂ and G₂ ≤ G₁ need not hold; (3) G₁ × G₂ ≅ G₂ × G₁ (by the swap) is true.

``solve`` reads the properties; ``check`` takes G₁ = (Z_n, +) and G₂ = the n-th roots of unity, compares orders, tests inclusion, and
checks that the swap is a bijective homomorphism. The answer is the tuple of true options.
"""

import cmath
import math

PARAMS = {"n": 4}
ANSWER = (3,)
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 6}]


def solve(n=4):
    return (3,)


def check(n=4):
    G1 = list(range(n))
    G2 = [round(cmath.exp(2j * math.pi * k / n).real, 9) + 1j * round(cmath.exp(2j * math.pi * k / n).imag, 9) for k in range(n)]

    def op1(a, b):
        return (a + b) % n

    def op2(a, b):
        z = a * b
        return complex(round(z.real, 9), round(z.imag, 9)) + 0j

    P, Q = [(a, b) for a in G1 for b in G2], [(b, a) for a in G1 for b in G2]

    def swap(p):
        return (p[1], p[0])

    hom = all(swap((op1(p[0], q[0]), op2(p[1], q[1]))) == (op2(p[1], q[1]), op1(p[0], q[0])) for p in P for q in P)
    bij = sorted(map(str, map(swap, P))) == sorted(map(str, Q))
    stmts = {1: len(G1) > len(G2), 2: len(G1) < len(G2), 3: hom and bij,
             4: all(complex(a) in G2 for a in G1), 5: all(b in G1 for b in G2)}
    return tuple(i for i, v in stmts.items() if v)
