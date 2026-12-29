"""ข้อ 13 — The region is below x + y = 5, to the right of x = 2 and above y = 1, with open edges: option 2.

``corners`` are the corners of the shaded triangle. The answer lists the options that give the region.
``check`` compares points of the plane."""
from fractions import Fraction

PARAMS = {'corners': ((2, 1), (4, 1), (2, 3))}
ANSWER = '2'
VARIANTS = [{'corners': ((1, 2), (3, 2), (1, 4))}, {'corners': ((4, 3), (2, 3), (4, 1))}]
RULES = (('<', '>', 1, '>', 2), ('<', '>', 2, '>', 1), ('<', '<', 4, '<', 3), ('>', '>', 2, '>', 1),
         ('>', '<', 4, '<', 3))


def holds(rule, x, y):
    s, a, p, b, q = rule
    return ((x + y < 5) if s == '<' else (x + y > 5)) and ((x < p) if a == '<' else (x > p)) and \
        ((y < q) if b == '<' else (y > q))


def solve(corners=((2, 1), (4, 1), (2, 3))):
    # the right angle (p, q) gives the lines x = p and y = q, the side it lies on gives the signs
    (p, q), (r, _), _ = corners
    side, sign = '<' if p + q < 5 else '>', '>' if r > p else '<'
    return ', '.join(str(i) for i, rule in enumerate(RULES, 1) if rule == (side, sign, p, sign, q)) or 'ไม่มี'


def check(corners=((2, 1), (4, 1), (2, 3))):
    def inside(x, y):
        turn = []
        for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1]):
            turn.append((x2 - x1) * (y - y1) - (y2 - y1) * (x - x1))
        return all(t > 0 for t in turn) or all(t < 0 for t in turn)
    points = [(Fraction(i, 2), Fraction(j, 2)) for i in range(-4, 16) for j in range(-4, 16)]
    return ', '.join(str(i) for i, r in enumerate(RULES, 1)
                     if all(inside(x, y) == holds(r, x, y) for x, y in points)) or 'ไม่มี'
