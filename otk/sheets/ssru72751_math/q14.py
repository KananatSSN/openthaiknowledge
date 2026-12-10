"""ข้อ 5.2 — α = (1)(1 2)(1 2 3)⋯(1 2 ⋯ 7) in S₇ (right to left) has order 6.

The answer is ∘(α). ``solve`` composes the cycles as permutation tuples; ``check`` traces each point through the cycles one at a
time, rightmost first, and takes the lcm of the cycle lengths of the result.
"""

from math import lcm

from otk.sheets.ssru72745_math._grp import compose, cycle

PARAMS = {"N": 7}
ANSWER = 6
VARIANTS = [{"N": 3}, {"N": 5}, {"N": 6}]


def solve(N=7):
    alpha = tuple(range(N))
    for k in range(2, N + 1):
        alpha = compose(alpha, cycle(N, *range(1, k + 1)))
    k, x = 1, alpha
    while x != tuple(range(N)):
        x, k = compose(x, alpha), k + 1
    return k


def check(N=7):
    def image(p):
        for k in range(N, 1, -1):                       # rightmost cycle (1 2 … N) acts first
            if p <= k:
                p = p % k + 1
        return p

    seen, out = set(), 1
    for start in range(1, N + 1):
        if start in seen:
            continue
        length, p = 0, start
        while p not in seen:
            seen.add(p)
            p, length = image(p), length + 1
        out = lcm(out, length)
    return out
