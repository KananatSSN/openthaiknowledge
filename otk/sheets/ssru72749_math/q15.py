"""ข้อ 15 — α = (1 2)²⁰²³(3 4)²⁵⁶⁶ = (1 2), β = (1 2)(2 3)(3 4)(4 5) = (1 2 3 4 5) (right to left): αβ = (1 2)(1 2 3 4 5) = (2 3 4 5), of order 4.

The answer is ∘(αβ). ``solve`` reduces the exponents mod 2 and reads off the 4-cycle; ``check`` multiplies the permutations out.
"""

from otk.sheets.ssru72745_math._grp import compose, cycle

PARAMS = {"a": 2023, "b": 2566}
ANSWER = 4
VARIANTS = [{"a": 2024}, {"b": 2567}, {"a": 2, "b": 1}]


def _order(p):
    k, x = 1, p
    while x != tuple(range(5)):
        x, k = compose(x, p), k + 1
    return k


def solve(a=2023, b=2566):
    # (1 2)^(a mod 2)(3 4)^(b mod 2)·(1 2 3 4 5): the cases by parity
    return {(1, 0): 4, (0, 0): 5, (1, 1): 3, (0, 1): 4}[(a % 2, b % 2)]


def check(a=2023, b=2566):
    e = tuple(range(5))
    alpha = e
    for _ in range(a):
        alpha = compose(alpha, cycle(5, 1, 2))
    for _ in range(b):
        alpha = compose(alpha, cycle(5, 3, 4))
    beta = compose(compose(compose(cycle(5, 1, 2), cycle(5, 2, 3)), cycle(5, 3, 4)), cycle(5, 4, 5))
    return _order(compose(alpha, beta))
