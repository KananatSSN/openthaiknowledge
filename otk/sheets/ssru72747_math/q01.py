"""ข้อ 1 — which statement about integers a, b holds? (5) a | (a + b)(a − b) = a² − b² ⇒ a | b²: true. (1) 4 | 2² but 4 ∤ 2; (2) 2 | −2 and
−2 | 2; (3) 2 | 2 but 4 ∤ 2; (4) 1·2 + 1·0 = 2 ≠ gcd(1, 1)… each fails.

Each statement is tested for every a, b (and x, y) in −N…N, zero divisors excluded where the statement needs a ≠ 0. ``solve``
tests divisibility with %, ``check`` by searching for the quotient. The answer is the tuple of true options.
"""

from math import gcd

PARAMS = {"N": 8}
ANSWER = (5,)
VARIANTS = [{"N": 3}, {"N": 5}, {"N": 10}]


def _true(N, div):
    rng = [v for v in range(-N, N + 1)]
    nz = [v for v in rng if v]
    stmts = {
        1: all(div(a, b) for a in nz for b in rng if div(a, b * b)),
        2: all(a == b for a in nz for b in nz if div(a, b) and div(b, a)),
        3: all(div(a * a, b) for a in nz for b in rng if div(a, b)),
        4: all(d == gcd(a, b) for a in rng for b in rng for x in range(-2, 3) for y in range(-2, 3) for d in [a * x + b * y]),
        5: all(div(a, b * b) for a in nz for b in rng if div(a, (a + b) * (a - b))),
    }
    return tuple(k for k, v in stmts.items() if v)


def solve(N=8):
    return _true(N, lambda a, b: b % a == 0)


def check(N=8):
    return _true(N, lambda a, b: any(a * q == b for q in range(-abs(b) - 1, abs(b) + 2)))
