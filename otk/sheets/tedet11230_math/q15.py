"""ข้อ 15 — EF, HI and KL are parallel; AB, CD, BH and CI share an end.

``check`` builds the prism with coordinates; e lists the ends of the edge."""
from cmath import rect
from math import pi

PARAMS = {'e': 'BC'}
ANSWER = 7
VARIANTS = [{'e': 'BH'}]


def solve(e='BC'):
    low = e[1] in 'GHIJKL' and e[0] in 'ABCDEF'
    return (6 - 1 if low else 4 - 1) + 4


def check(e='BC'):
    p = {}
    for k in range(6):
        z = rect(1, pi * k / 3)
        p['ABCDEF'[k]] = (z.real, z.imag, 1.0)
        p['GHIJKL'[k]] = (z.real, z.imag, 0.0)
    edges = [frozenset(s) for s in ('AB', 'BC', 'CD', 'DE', 'EF', 'FA', 'GH', 'HI', 'IJ', 'JK', 'KL', 'LG', 'AG', 'BH', 'CI', 'DJ', 'EK', 'FL')]
    def way(s):
        a, b = sorted(s)
        return [y - x for x, y in zip(p[a], p[b])]
    u = way(e)
    n = 0
    for s in edges:
        if s != frozenset(e):
            v = way(s)
            flat = abs(u[1] * v[2] - u[2] * v[1]) + abs(u[2] * v[0] - u[0] * v[2]) + abs(u[0] * v[1] - u[1] * v[0]) < 1e-9
            n += flat or len(s & set(e)) == 1
    return n

