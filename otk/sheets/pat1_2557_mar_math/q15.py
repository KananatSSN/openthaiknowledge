"""ข้อ 15 — 30/(n(n − 1)) = 1/8 gives n = 16, so 10 women. (20·45 + 15·10 + 6)/4368 = 22/91.

``men`` men, ``chance`` for two men out of two, then ``pick`` people with at least ``least`` men. ``check`` lists the
committees."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'men': 6, 'chance': Fraction(1, 8), 'pick': 5, 'least': 3}
ANSWER = Fraction(22, 91)
VARIANTS = [{'chance': Fraction(1, 3)}, {'men': 4, 'chance': Fraction(2, 15), 'pick': 4, 'least': 2}, {'least': 1, 'pick': 3}]


def solve(men, chance, pick, least):
    n = next(n for n in range(men, 200) if n * (n - 1) * chance == men * (men - 1))
    return Fraction(sum(comb(men, k) * comb(n - men, pick - k) for k in range(least, pick + 1)), comb(n, pick))


def check(men, chance, pick, least):
    for n in range(men + 1, 30):
        pairs = list(combinations(range(n), 2))
        if Fraction(sum(b < men for _, b in pairs), len(pairs)) == chance:
            groups = list(combinations(range(n), pick))
            return Fraction(sum(sum(p < men for p in g) >= least for g in groups), len(groups))
    return None
