"""ข้อ 5 — A = 9/20 and B = −1/30, so A − B = 29/60.

``check`` rolls the net into a cube to find the opposite faces; n is the 30."""
from fractions import Fraction

PARAMS = {'n': 30}
ANSWER = 89
VARIANTS = [{'n': 40}]


def solve(n=30):
    A, B = -1 / Fraction(-20, 9), -1 / Fraction(n)
    v = A - B
    return v.numerator + v.denominator


def check(n=30):
    net = {(0, 0): Fraction(-24, 10), (0, 1): Fraction(n), (0, 2): Fraction(5, 12), (1, 2): 'A', (1, 3): 'B', (1, 4): Fraction(-20, 9)}
    side = {}
    todo = [((0, 0), (0, 0, 1), (1, 0, 0), (0, 1, 0))]   # the cell, its outer direction, and the directions right and down
    while todo:
        cell, z, x, y = todo.pop()
        if cell in side or cell not in net:
            continue
        side[cell] = z
        neg = lambda v: tuple(-t for t in v)
        r, c = cell
        todo += [((r, c + 1), x, neg(z), y), ((r, c - 1), neg(x), z, y), ((r + 1, c), y, x, neg(z)), ((r - 1, c), neg(y), x, z)]
    value = {}
    for a, u in side.items():
        for b, w in side.items():
            if all(p == -q for p, q in zip(u, w)):
                if isinstance(net[a], str):
                    value[net[a]] = -1 / net[b]
                elif not isinstance(net[b], str) and net[a] * net[b] != -1:
                    return None
    v = value['A'] - value['B']
    return v.numerator + v.denominator

