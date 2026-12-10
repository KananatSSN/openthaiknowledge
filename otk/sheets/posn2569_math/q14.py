"""ข้อ 14 — the group is N(1 − 1/5 − 8/13) = 12N/65 with 65 | N, so it is a multiple of 12; in 20–30 that is 24.

The answer is the group size for fractions f₁, f₂ and the range lo–hi. ``check`` tries every row length."""

from fractions import Fraction

PARAMS = {'f1': (1, 5), 'f2': (8, 13), 'lo': 20, 'hi': 30}
ANSWER = 24
VARIANTS = [{'lo': 30, 'hi': 40}, {'f1': (1, 4), 'f2': (1, 3), 'lo': 6, 'hi': 14}, {'f1': (2, 7), 'f2': (1, 2), 'lo': 10, 'hi': 14}]


def solve(f1=(1, 5), f2=(8, 13), lo=20, hi=30):
    from math import lcm
    g = 1 - Fraction(*f1) - Fraction(*f2)
    step = lcm(f1[1], f2[1])
    out = [int(g * N) for N in range(step, 10 ** 5, step) if lo <= g * N <= hi]
    assert len(out) == 1
    return out[0]


def check(f1=(1, 5), f2=(8, 13), lo=20, hi=30):
    out = set()
    for N in range(1, 10 ** 5):
        if (N * f1[0]) % f1[1] == 0 and (N * f2[0]) % f2[1] == 0:
            G = N - N * f1[0] // f1[1] - N * f2[0] // f2[1]
            if lo <= G <= hi:
                out.add(G)
    return out.pop() if len(out) == 1 else None
