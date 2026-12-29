"""ข้อ 12 — D_r = {−1, 0, 1} since x² + 1 must be in A; R_s = {−3, …, 3}; R_s − D_r = {−3, −2, 2, 3}.

``lo`` and ``hi`` are the ends of A. ``check`` writes out both relations."""
PARAMS = {'lo': -4, 'hi': 3}
ANSWER = 4
VARIANTS = [{'hi': 5}, {'lo': -1, 'hi': 3}]


def solve(lo=-4, hi=3):
    domain = {x for x in range(lo, hi + 1) if x * x + 1 <= hi}
    span = {y for y in range(lo, hi + 1) if abs(y) <= hi}
    return len(span - domain)


def check(lo=-4, hi=3):
    A = range(lo, hi + 1)
    r = [(x, y) for x in A for y in A if y == x * x + 1]
    s = [(x, y) for x in A for y in A if abs(y) == x]
    return len({y for _, y in s} - {x for x, _ in r})
