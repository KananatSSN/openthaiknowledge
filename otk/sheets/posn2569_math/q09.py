"""ข้อ 9 — with at most two of each power the sum's base-3 digits recover the draw, and three equal powers carry to a single higher power
that no other draw gives, so all C(8, 3) = 56 multisets give different sums.

The answer is the number of sums for k powers of b and t draws (t ≤ b). ``check`` lists every draw."""

PARAMS = {'b': 3, 'k': 6, 't': 3}
ANSWER = 56
VARIANTS = [{'k': 5}, {'b': 4, 'k': 5}, {'b': 5, 'k': 4, 't': 4}]


def solve(b=3, k=6, t=3):
    from math import comb
    assert t <= b
    return comb(k + t - 1, t)


def check(b=3, k=6, t=3):
    from itertools import product
    return len({sum(p) for p in product([b ** i for i in range(k)], repeat=t)})
