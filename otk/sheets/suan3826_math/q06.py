"""ข้อ 6 — the glasses are 1/5, 1/10, …, 1/30 sugar; 1/5, 1/15 and 1/30 average 1/10, so the jug of the other three is
(1/10 + 1/20 + 1/25)/3 = 19/300 = 6 1/3% sugar.

The answer is the percentage. ``check`` tries every choice of three glasses."""

from fractions import Fraction

PARAMS = {'ks': (4, 9, 14, 19, 24, 29), 'target': 9}
ANSWER = 19 / 3
VARIANTS = [{'ks': (4, 9, 14, 19, 44, 29)}, {'ks': (4, 9, 14, 25, 24, 29)}, {'ks': (4, 20, 14, 19, 24, 29)}]
TOL = 1e-9
NOTE = 'Variants change one glass so that exactly one triple still mixes to 1:9.'


def solve(ks=(4, 9, 14, 19, 24, 29), target=9):
    from itertools import combinations
    fr = [Fraction(1, k + 1) for k in ks]
    t = Fraction(1, target + 1)
    hits = [c for c in combinations(range(len(ks)), 3) if sum(fr[i] for i in c) == 3 * t]
    assert len(hits) == 1
    rest = [fr[i] for i in range(len(ks)) if i not in hits[0]]
    return float(100 * sum(rest) / len(rest))


def check(ks=(4, 9, 14, 19, 24, 29), target=9):
    from itertools import combinations
    hits = [c for c in combinations(ks, 3) if abs(sum(1 / (k + 1) for k in c) / 3 - 1 / (target + 1)) < 1e-12]
    rest = list(ks)
    for k in hits[0]:
        rest.remove(k)
    sugar = sum(1 / (k + 1) for k in rest)
    return 100 * sugar / len(rest)
