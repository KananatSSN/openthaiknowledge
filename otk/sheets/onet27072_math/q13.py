"""ข้อ 13 — The line meets the rectangle at (−3, 1.5) and (−2/3, 5), both in quadrant 2.

``check`` looks for changes of sign on the four sides; c is the 12."""
PARAMS = {'c': 12}
ANSWER = 2
VARIANTS = [{'c': -12}]


def solve(c=12):
    pts = [(x, (c + 3 * x) / 2) for x in (-3, 3)] + [((2 * y - c) / 3, y) for y in (-5, 5)]
    q = {(1 if y > 0 else 4) if x > 0 else (2 if y > 0 else 3) for x, y in pts if abs(x) <= 3 and abs(y) <= 5}
    return q.pop() if len(q) == 1 else tuple(sorted(q))


def check(c=12):
    corner = [(-3, 5), (3, 5), (3, -5), (-3, -5)]
    q = set()
    for (x0, y0), (x1, y1) in zip(corner, corner[1:] + corner[:1]):
        f0, f1 = 2 * y0 - 3 * x0 - c, 2 * y1 - 3 * x1 - c
        if f0 * f1 < 0:
            t = f0 / (f0 - f1)
            x, y = x0 + t * (x1 - x0), y0 + t * (y1 - y0)
            q.add({(True, True): 1, (False, True): 2, (False, False): 3, (True, False): 4}[x > 0, y > 0])
    return q.pop() if len(q) == 1 else tuple(sorted(q))

