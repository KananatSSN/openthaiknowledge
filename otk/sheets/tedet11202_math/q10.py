"""ข้อ 10 — Only two angles beside AB fix the triangle. The answer is the option number.

``check`` looks for two different triangles with the same measures; o lists the measures."""
from fractions import Fraction

PARAMS = {'o': [('AC', 'C'), ('AC', 'B'), ('BC', 'A'), ('BC', 'C'), ('A', 'B')]}
ANSWER = 5
VARIANTS = [{'o': [('AC', 'B'), ('BC', 'A'), ('BC', 'C'), ('A', 'B'), ('AC', 'C')]}]


def solve(o=[('AC', 'C'), ('AC', 'B'), ('BC', 'A'), ('BC', 'C'), ('A', 'B')]):
    def fixed(x):
        x = set(x)
        angles = x & set('ABC')
        if len(angles) == 2:
            return True
        # one more side: the angle has to lie between it and AB
        side = (x - angles).pop()
        return angles == {(set(side) & set('AB')).pop()}


    return next(k for k, x in enumerate(o, 1) if fixed(x))


def check(o=[('AC', 'C'), ('AC', 'B'), ('BC', 'A'), ('BC', 'C'), ('A', 'B')]):
    def measure(bc, ca, what):
        # squares of sides and cosines with AB = 1; exact fractions
        a, b, c = bc, ca, Fraction(1)
        if what in ('BC', 'AC'):
            return a if what == 'BC' else b
        x, y, z = {'A': (b, c, a), 'B': (a, c, b), 'C': (a, b, c)}[what]
        return (x * x + y * y - z * z) / (2 * x * y)


    shapes = [(Fraction(i, 12), Fraction(j, 12)) for i in range(1, 37) for j in range(1, 37) if abs(i - j) < 12 < i + j]
    for k, x in enumerate(o, 1):
        if len({(measure(p, r, x[0]), measure(p, r, x[1])) for p, r in shapes}) == len(shapes):
            return k

