"""ข้อ 6.2 — α = (1 3 5 7 9 11 13 15)(1 4 7 10 13)(1 5 9 13) in S₁₅ (right to left) has order 12.

The answer is ∘(α). ``solve`` multiplies tuples, ``check`` traces points (``_perm``).
"""

from ._perm import by_tracing, by_tuples, order

PARAMS = {"cycles": ((1, 3, 5, 7, 9, 11, 13, 15), (1, 4, 7, 10, 13), (1, 5, 9, 13))}
ANSWER = 12
VARIANTS = [{"cycles": ((1, 2, 3), (4, 5))}, {"cycles": ((1, 3, 5, 7, 9, 11, 13, 15),)}, {"cycles": ((1, 5, 9, 13), (2, 6))}]


def solve(cycles=((1, 3, 5, 7, 9, 11, 13, 15), (1, 4, 7, 10, 13), (1, 5, 9, 13))):
    return order(by_tuples(15, cycles))


def check(cycles=((1, 3, 5, 7, 9, 11, 13, 15), (1, 4, 7, 10, 13), (1, 5, 9, 13))):
    return order(by_tracing(15, cycles))
