"""ข้อ 5 — for α, β ∈ S_n (n = 5): only (αβ)⁻¹ = β⁻¹α⁻¹ always holds; the order and square rules fail ((1 2)(2 3) has order 3).

``solve`` reads the group laws; ``check`` tests each statement on every pair in S_n. The answer is the tuple of true options.
"""

from math import lcm

from otk.sheets.ssru72745_math._grp import compose, inverse, symmetric

PARAMS = {"n": 5}
ANSWER = (5,)
VARIANTS = [{"n": 3}, {"n": 4}, {"n": 2}]


def solve(n=5):
    return {1: (1, 2, 3, 4, 5), 2: (4, 5)}.get(n, (5,))      # S₁, S₂ are abelian with only e, (1 2)


def check(n=5):
    G = symmetric(n)
    e = tuple(range(n))

    def order(a):
        k, x = 1, a
        while x != e:
            x, k = compose(x, a), k + 1
        return k

    stmts = {k: True for k in range(1, 6)}
    for a in G:
        for b in G:
            ab = compose(a, b)
            stmts[1] &= order(ab) == order(b) * order(b)
            stmts[2] &= order(ab) == lcm(order(a), order(b))
            stmts[3] &= compose(a, a) != compose(b, b) or a == b
            stmts[4] &= compose(ab, ab) == compose(compose(b, b), compose(a, a))
            stmts[5] &= inverse(ab) == compose(inverse(b), inverse(a))
    return tuple(k for k, v in stmts.items() if v)
