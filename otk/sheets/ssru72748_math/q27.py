"""ข้อ 18.1 — Z_p[x]/⟨x² + c⟩ (p = 5) is a field of p² elements iff x² + c is irreducible, iff −c is not a square mod p: c = 2 or 3.

The answer is the tuple of such c. ``solve`` uses Euler's criterion; ``check`` builds each quotient and inverts every nonzero element.
"""

PARAMS = {"p": 5}
ANSWER = (2, 3)
VARIANTS = [{"p": 3}, {"p": 7}, {"p": 11}]


def solve(p=5):
    return tuple(c for c in range(1, p) if pow(-c % p, (p - 1) // 2, p) == p - 1)


def check(p=5):
    out = []
    for c in range(p):
        els = [(a, b) for a in range(p) for b in range(p)]

        def mul(u, v, c=c):
            return ((u[0] * v[0] - c * u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

        if all(any(mul(u, v) == (1, 0) for v in els) for u in els if u != (0, 0)):
            out.append(c)
    return tuple(out)
