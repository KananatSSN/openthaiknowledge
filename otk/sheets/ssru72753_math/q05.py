"""ข้อ 1.5 — α = (1 2 3)(2 3 4)(3 4 5) in S₅, right to left: α = (1 2)(3 5)… of order 2 (left to right it would have order 5).

The answer is ∘(α). ``solve`` multiplies tuples, ``check`` traces each point (``_perm``).
"""

from ._perm import by_tracing, by_tuples, order

PARAMS = {"cycles": ((1, 2, 3), (2, 3, 4), (3, 4, 5))}
ANSWER = 2
VARIANTS = [{"cycles": ((1, 2), (2, 3))}, {"cycles": ((1, 2, 3, 4, 5),)}, {"cycles": ((1, 3), (2, 4, 5), (1, 5))}]
NOTE = ("The paper does not say which way products compose; the course's printed keys (e.g. MAC3310 1/2564) compose right to left, "
        "which gives 2 (left to right gives 5). The transcriber left it blank.")


def solve(cycles=((1, 2, 3), (2, 3, 4), (3, 4, 5))):
    return order(by_tuples(5, cycles))


def check(cycles=((1, 2, 3), (2, 3, 4), (3, 4, 5))):
    return order(by_tracing(5, cycles))
