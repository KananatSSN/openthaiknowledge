"""ข้อ 56 — 199 − 22 = 177 multiples of 5 among 889 tickets: 177/889.

``check`` counts the tickets."""
from fractions import Fraction

PARAMS = {'lo': 111, 'hi': 999, 'm': 5}
ANSWER = Fraction(177, 889)
VARIANTS = [{'m': 7}, {'lo': 100}, {'lo': 25, 'hi': 300, 'm': 4}]


def solve(lo=111, hi=999, m=5):
    return Fraction(hi // m - (lo - 1) // m, hi - lo + 1)


def check(lo=111, hi=999, m=5):
    tickets = range(lo, hi + 1)
    return Fraction(sum(1 for t in tickets if t % m == 0), len(tickets))
