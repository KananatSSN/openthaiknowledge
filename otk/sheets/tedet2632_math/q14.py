"""ข้อ 14 — The hole has four corners and one right angle, at the corner of the window. The answer is the option number.

``check`` compares the lengths of the sides at the right angle; o lists the options by corners and right angles."""
PARAMS = {'o': ((3, 0), (4, 1), (5, 1), (4, 0), (4, 0))}
ANSWER = 2
VARIANTS = [{'o': ((3, 0), (4, 0), (5, 1), (4, 1), (4, 0))}]


def solve(o=((3, 0), (4, 1), (5, 1), (4, 0), (4, 0))):
    hole = ((0, 0), (58, 0), (72, 104), (0, 34))
    right = 0
    for i in range(4):
        (a, b), (c, d), (e, f) = hole[i], hole[i - 1], hole[(i + 1) % 4]
        right += (c - a) * (e - a) + (d - b) * (f - b) == 0
    return o.index((4, right)) + 1


def check(o=((3, 0), (4, 1), (5, 1), (4, 0), (4, 0))):
    side = lambda p, r: (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2
    hole = ((0, 0), (58, 0), (72, 104), (0, 34))
    right = sum(side(hole[i], hole[i - 1]) + side(hole[i], hole[i - 3]) == side(hole[i - 1], hole[i - 3]) for i in range(4))
    return next(k for k, w in enumerate(o, 1) if w == (len(hole), right))

