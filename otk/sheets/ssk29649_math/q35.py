"""ข้อ 1.35 — the unlabelled slice is 100 − 92 = 8%; the top (35%) beats it by 27% of 50000 = 13500.

The answer is the gap. ``check`` counts votes."""

from fractions import Fraction

PARAMS = {'n': 50000, 'pct': (35, 24, 18, 15)}
ANSWER = 13500
VARIANTS = [{'n': 40000}, {'pct': (30, 24, 18, 15)}, {'pct': (35, 20, 18, 15)}]


def solve(n=50000, pct=(35, 24, 18, 15)):
    rest = 100 - sum(pct)
    allp = list(pct) + [rest]
    v = Fraction(n * (max(allp) - min(allp)), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(n=50000, pct=(35, 24, 18, 15)):
    votes = [n * p // 100 for p in pct]
    votes.append(n - sum(votes))
    return max(votes) - min(votes)
