"""ข้อ 48 — 3 of the 4 tickets.

``check`` counts the tickets."""
from fractions import Fraction as F

PARAMS = {'tickets': (100, 100, 50, 30)}
ANSWER = 0.75
VARIANTS = [{'tickets': (100, 50, 30, 30)}]


def solve(tickets=(100, 100, 50, 30)):
    return 1 - F(tickets.count(30), len(tickets))


def check(tickets=(100, 100, 50, 30)):
    return F(sum(t in (100, 50) for t in tickets), len(tickets))
