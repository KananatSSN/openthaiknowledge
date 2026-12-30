"""ข้อ 25 — 11 · 12 · 1 · 2, 3 · 4 · 9 · 10 and 5 · 6 · 7 · 8.

``check`` looks for the cuts that do not cross; m is the last number of the clock."""
from fractions import Fraction
from itertools import combinations, product
from math import prod

PARAMS = {'m': 12}
ANSWER = 264
VARIANTS = [{'m': 11}]


def solve(m=12):
    third = Fraction(m * (m + 1) // 2, 3)
    best = set()
    for a, b in product(range(m), range(1, m)):
        one = [(a + k) % m + 1 for k in range(b)]
        if sum(one) != third:
            continue
        rest = [(a + k) % m + 1 for k in range(b, m)]
        # the second cut takes a run out of the rest
        for c in range(len(rest)):
            for d in range(c + 1, len(rest) + 1):
                two = rest[c:d]
                three = rest[:c] + rest[d:]
                if three and sum(two) == third:
                    best |= {prod(one), prod(two), prod(three)}
    return min(best)


def check(m=12):
    # parts with equal sums made of at most two runs, checked over all colourings that belong to two chords
    best = []
    for cuts in product(combinations(range(m), 2), repeat=2):
        (a, b), (c, d) = cuts
        if cuts[0] >= cuts[1] or a < c < b < d or c < a < d < b:
            continue
        parts = {}
        for n in range(1, m + 1):
            parts.setdefault((a < n <= b, c < n <= d), []).append(n)
        sums = {sum(p) for p in parts.values()}
        if len(parts) == 3 and len(sums) == 1:
            best += [prod(p) for p in parts.values()]
    return min(best)

