"""ข้อ 21 — Three in every small picture 2, and three with their middle lines.

``check`` looks for the four sides by points; n is the number of the picture."""
from itertools import product

PARAMS = {'n': 3}
ANSWER = 12
VARIANTS = [{'n': 2}]


def solve(n=3):
    size = 2 ** (n - 1)
    roads = set()


    def draw(x, y, s):
        for k in range(s):
            roads.update({((x + k, y), (1, 0)), ((x, y + k), (0, 1)), ((x + k, y + s - k), (1, -1))})
        if s > 1:
            for a, b in ((0, 0), (s // 2, 0), (0, s // 2)):
                draw(x + a, y + b, s // 2)


    def line(x, y, d, m):
        return all(((x + d[0] * k, y + d[1] * k), d) in roads for k in range(m))


    draw(0, 0, size)
    count = 0
    for u, v in (((1, 0), (0, 1)), ((1, 0), (1, -1)), ((0, 1), (1, -1))):
        for x, y, a, b in product(range(size + 1), range(size + 1), range(1, size + 1), range(1, size + 1)):
            far = (x + b * v[0], y + b * v[1])
            side = (x + a * u[0], y + a * u[1])
            count += line(x, y, u, a) and line(*far, u, a) and line(x, y, v, b) and line(*side, v, b)
    return count


def check(n=3):
    # rows of small triangles, points by height and place; keep the lines of a triangle as sets of points
    size = 2 ** (n - 1)
    lines = []


    def draw(x, y, s):
        lines.extend([[(x + k, y) for k in range(s + 1)], [(x, y + k) for k in range(s + 1)], [(x + k, y + s - k) for k in range(s + 1)]])
        if s > 1:
            for a, b in ((0, 0), (s // 2, 0), (0, s // 2)):
                draw(x + a, y + b, s // 2)


    draw(0, 0, size)
    steps = {frozenset(t) for row in lines for t in zip(row, row[1:])}


    def joined(p, q):
        n_steps = max(abs(p[0] - q[0]), abs(p[1] - q[1]))
        if not n_steps or (p[0] != q[0] and p[1] != q[1] and sum(p) != sum(q)):
            return False
        way = [(p[0] + (q[0] - p[0]) * k // n_steps, p[1] + (q[1] - p[1]) * k // n_steps) for k in range(n_steps + 1)]
        return all(frozenset(t) in steps for t in zip(way, way[1:]))


    points = sorted({t for row in lines for t in row})
    found = set()
    for p in points:
        ends = [q for q in points if joined(p, q)]
        for q, r in product(ends, ends):
            s = (q[0] + r[0] - p[0], q[1] + r[1] - p[1])
            if (q[0] - p[0]) * (r[1] - p[1]) != (q[1] - p[1]) * (r[0] - p[0]) and joined(q, s) and joined(r, s):
                found.add(frozenset((p, q, r, s)))
    return len(found)

