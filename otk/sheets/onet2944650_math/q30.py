"""ข้อ 30 — Seven routes, three of them through H: ABDHJ, ABEHJ and ACEHJ.

``solve`` multiplies the ways to H and on from H; ``check`` lists the routes."""
from fractions import Fraction

PARAMS = {'via': 'H'}
ANSWER = '3/7'
VARIANTS = [{'via': 'F'}]
ROADS = {'A': 'BC', 'B': 'DE', 'C': 'EF', 'D': 'GH', 'E': 'HI', 'F': 'I', 'G': 'J', 'H': 'J', 'I': 'J', 'J': ''}


def ways(p, q):
    return 1 if p == q else sum(ways(r, q) for r in ROADS[p])


def solve(via='H'):
    return str(Fraction(ways('A', via) * ways(via, 'J'), ways('A', 'J')))


def check(via='H'):
    routes, done = ['A'], []
    while routes:
        r = routes.pop()
        if r[-1] == 'J':
            done.append(r)
        routes += [r + x for x in ROADS[r[-1]]]
    return str(Fraction(sum(via in r for r in done), len(done)))
