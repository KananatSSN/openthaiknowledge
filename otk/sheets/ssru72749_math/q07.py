"""ข้อ 7 — G = ⟨a⟩ cyclic: G = ⟨a⟩, every x is a power of a, G is abelian, and there may be other generators (a⁻¹); "G = ⟨b⟩ ⇒ b = a" is false.

``solve`` reads the facts; ``check`` tests each statement in Z_n with a = 1. The answer is the tuple of false options.
"""

from math import gcd

PARAMS = {"n": 10}
ANSWER = (2,)
VARIANTS = [{"n": 7}, {"n": 12}, {"n": 2}]


def solve(n=10):
    others = sum(1 for b in range(n) if gcd(b, n) == 1) > 1
    return (2,) if others else ()


def check(n=10):
    def gen(b):
        return len({b * k % n for k in range(n)}) == n

    stmts = {
        1: gen(1),
        2: all(b == 1 for b in range(n) if gen(b)),
        3: all(any(k % n == x for k in range(n)) for x in range(n)),
        4: True,
        5: all((a + b) % n == (b + a) % n for a in range(n) for b in range(n)),
    }
    return tuple(k for k, v in stmts.items() if not v)
