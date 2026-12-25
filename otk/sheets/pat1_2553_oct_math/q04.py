"""ข้อ 4 — r₁ has (0, 2) and (0, −2). In r₂ the sign of y is that of x, so there is one y for each x: a function. r₃ and r₄ have two y for x = 0.

``one`` and ``two`` are the signs between xy and 0 in r₁ and r₂. The answer lists the functions. ``check`` uses points with
rational coordinates."""
from fractions import Fraction

PARAMS = {'one': '>=', 'two': '>'}
ANSWER = (2,)
VARIANTS = [{'one': '>'}, {'two': '>='}, {'two': '!='}]


def solve(one, two):
    # on the circle a strict sign fixes the sign of y; x = 0 or both signs allowed gives two values
    strict = ('>', '<')
    return tuple(i for i, r in enumerate((one in strict, two in strict, False, False), 1) if r)


def check(one, two):
    test = {'>': lambda v: v > 0, '>=': lambda v: v >= 0, '<': lambda v: v < 0, '!=': lambda v: v != 0}
    ring = [(Fraction(2 * a, 5), Fraction(2 * b, 5)) for a in range(-5, 6) for b in range(-5, 6) if a * a + b * b == 25]
    grid = [(x, y) for x in range(-3, 4) for y in range(-3, 4)]
    relations = ([(x, y) for x, y in ring if x >= 0 and test[one](x * y)], [(x, y) for x, y in ring if test[two](x * y)],
                 [(x, y) for x, y in grid if abs(abs(x) - abs(y)) == 1], [(x, y) for x, y in grid if abs(x - y) == 1])
    return tuple(i for i, r in enumerate(relations, 1) if len({x for x, _ in r}) == len(set(r)))
