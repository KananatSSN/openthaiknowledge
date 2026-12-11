"""ข้อ 7 — a₅(r² − 1) = 50 and a₅(r + 1) = 25 divide to r − 1 = 2, r = 3.

The answer is r for a₇ − a₅ = D and a₆ + a₅ = S. ``check`` searches r on a grid of fractions."""

from fractions import Fraction

PARAMS = {'D': 50, 'S': 25}
ANSWER = 3
VARIANTS = [{'D': 30, 'S': 10}, {'D': 48, 'S': 8}, {'D': -6, 'S': 4}]


def solve(D=50, S=25):
    return 1 + Fraction(D, S)


def check(D=50, S=25):
    hits = []
    for r in {Fraction(k, q) for q in range(1, 5) for k in range(-40, 41)}:
        if r == -1:
            continue
        a5 = Fraction(S) / (r + 1)
        if a5 * r * r - a5 == D:
            hits.append(r)
    return hits[0] if len(hits) == 1 else None
