"""ข้อ 1 — which statement about integers is false? (2) a | (b + c) ⇒ a | b or a | c (2 | 1 + 1). The others hold: transitivity, a | b ⇒ a | b²,
Bézout, and a | (a + b)² = a² + 2ab + b² ⇒ a | b².

Each statement is tested for every a, b, c in −N…N (a ≠ 0). ``solve`` tests divisibility with % and Bézout by extended Euclid;
``check`` searches quotients and coefficients. The answer is the tuple of false options.
"""

import math

PARAMS = {"N": 7}
ANSWER = (2,)
VARIANTS = [{"N": 3}, {"N": 5}, {"N": 9}]


def _egcd(a, b):
    if b == 0:
        return (abs(a), (1 if a >= 0 else -1), 0)
    g, x, y = _egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def _false(N, div, bez):
    rng = range(-N, N + 1)
    nz = [v for v in rng if v]
    stmts = {
        1: all(div(a, c) for a in nz for b in nz for c in rng if div(a, b) and div(b, c)),
        2: all(div(a, b) or div(a, c) for a in nz for b in rng for c in rng if div(a, b + c)),
        3: all(div(a, b * b) for a in nz for b in rng if div(a, b)),
        4: all(bez(a, b) for a in rng for b in rng),
        5: all(div(a, b * b) for a in nz for b in rng if div(a, (a + b) ** 2)),
    }
    return tuple(k for k, v in stmts.items() if not v)


def solve(N=7):
    def bez(a, b):
        g, x, y = _egcd(a, b)
        return a * x + b * y == math.gcd(a, b)

    return _false(N, lambda a, b: b % a == 0, bez)


def check(N=7):
    def div(a, b):
        return any(a * q == b for q in range(-abs(b) - 1, abs(b) + 2))

    def bez(a, b):
        g = math.gcd(a, b)
        return any(a * x + b * y == g for x in range(-N - 1, N + 2) for y in range(-N - 1, N + 2))

    return _false(N, div, bez)
