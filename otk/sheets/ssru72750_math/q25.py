"""ข้อ 18.1 — Z_p[x]/⟨x² + x + c⟩ (p = 3) is a field of order p² iff x² + x + c has no root: c = 2 (c = 0 gives x(x + 1), c = 1 gives (x − 1)²).

The answer is the tuple of such c. ``solve`` tests for roots; ``check`` builds each quotient and inverts every nonzero element.
"""

PARAMS = {"p": 3}
ANSWER = (2,)
VARIANTS = [{"p": 2}, {"p": 5}, {"p": 7}]


def solve(p=3):
    return tuple(c for c in range(p) if all((r * r + r + c) % p for r in range(p)))


def check(p=3):
    out = []
    els = [(a, b) for a in range(p) for b in range(p)]
    for c in range(p):
        def mul(u, v, c=c):
            # x² = −x − c
            a0 = u[0] * v[0]
            a1 = u[0] * v[1] + u[1] * v[0]
            a2 = u[1] * v[1]
            return ((a0 - c * a2) % p, (a1 - a2) % p)

        if all(any(mul(u, v) == (1, 0) for v in els) for u in els if u != (0, 0)):
            out.append(c)
    return tuple(out)
