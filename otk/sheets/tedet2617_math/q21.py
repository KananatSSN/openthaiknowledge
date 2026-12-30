"""ข้อ 21 — A triangular overlap keeps a corner of a sheet, so it has a right angle. The answer is the option number.

``check`` looks for overlaps on a grid of small sheets; o names the options."""
from fractions import Fraction
from itertools import product

PARAMS = {'o': ('square', 'right triangle', 'equilateral triangle', 'pentagon', 'hexagon')}
ANSWER = 3
VARIANTS = [{'o': ('square', 'equilateral triangle', 'right triangle', 'pentagon', 'hexagon')}]


def solve(o=('square', 'right triangle', 'equilateral triangle', 'pentagon', 'hexagon')):
    # the sides of an overlap run in at most four directions, two and two at right angles
    # three sides therefore include two that are at right angles
    right = {'square': True, 'right triangle': True, 'equilateral triangle': False}
    return next(k for k, w in enumerate(o, 1) if not right.get(w, True))


def check(o=('square', 'right triangle', 'equilateral triangle', 'pentagon', 'hexagon')):
    def cut(poly, a, b, c):
        # the part of the polygon with ax + by <= c
        out = []
        for p, r in zip(poly, poly[1:] + poly[:1]):
            u, v = a * p[0] + b * p[1] - c, a * r[0] + b * r[1] - c
            if u <= 0:
                out.append(p)
            if u * v < 0:
                s = Fraction(u, u - v)
                out.append((p[0] + s * (r[0] - p[0]), p[1] + s * (r[1] - p[1])))
        return out
    seen = set()
    for w, h, x, y in product((4, 6, 9), (4, 6, 9), range(-6, 7), range(-6, 7)):
        for dx, dy in ((1, 0), (1, 1)):
            poly = [(Fraction(0), Fraction(0)), (Fraction(6), Fraction(0)), (Fraction(6), Fraction(5)), (Fraction(0), Fraction(5))]
            for a, b, c in ((-dx, -dy, -x), (dx, dy, x + w), (dy, -dx, -y), (-dy, dx, y + h)):
                poly = cut(poly, a, b, c) if poly else poly
            n = len(poly)
            if n < 3 or len(set(poly)) < n:
                continue
            side = [(poly[i][0] - poly[i - 1][0], poly[i][1] - poly[i - 1][1]) for i in range(n)]
            if any(side[i][0] * side[i - 1][1] == side[i][1] * side[i - 1][0] for i in range(n)):
                continue
            square = [side[i][0] * side[i - 1][0] + side[i][1] * side[i - 1][1] == 0 for i in range(n)]
            long = {s[0] ** 2 + s[1] ** 2 for s in side}
            if n == 3:
                seen.add('right triangle' if any(square) else 'equilateral triangle' if len(long) == 1 else 'other')
            elif n == 4 and all(square) and len(long) == 1:
                seen.add('square')
            elif n > 4:
                seen.add({5: 'pentagon', 6: 'hexagon'}.get(n, 'more'))
    missing = [k for k, w in enumerate(o, 1) if w not in seen]
    return missing[0] if len(missing) == 1 else None

