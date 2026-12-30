"""ข้อ 24 — Ten different polygons.

``check`` compares perimeters and outlines; p lists the squares of one piece."""
PARAMS = {'p': ((0, 0), (1, 0), (0, 1), (1, 1), (0, 2))}
ANSWER = 10
VARIANTS = [{'p': ((0, 0), (1, 0), (0, 1))}]


STEP = ((1, 0), (-1, 0), (0, 1), (0, -1))


def shift(s):
    a, b = min(x for x, _ in s), min(y for _, y in s)
    return frozenset((x - a, y - b) for x, y in s)


def views(s):
    out = set()
    for f in (1, -1):
        t = [(f * x, y) for x, y in s]
        for _ in range(4):
            t = [(-y, x) for x, y in t]
            out.add(shift(t))
    return out


def walls(s, i, j):
    """The whole sides of the shape that look in the direction (i, j), as sets of squares."""
    free, out = {(x, y) for x, y in s if (x + i, y + j) not in s}, []
    while free:
        x, y = min(free)
        side = set()
        while (x, y) in free:
            side.add((x, y))
            free.remove((x, y))
            x, y = x + abs(j), y + abs(i)
        out.append(side)
    return out


def solve(p=((0, 0), (1, 0), (0, 1), (1, 1), (0, 2))):
    base = frozenset(p)
    found = set()
    for g in views(base):
        for x in range(-4, 5):
            for y in range(-4, 5):
                h = {(a + x, b + y) for a, b in g}
                if h & base:
                    continue
                touch = [(a, b, i, j) for a, b in base for i, j in STEP if (a + i, b + j) in h]
                ways = {(i, j) for a, b, i, j in touch}
                if len(ways) == 1:
                    i, j = ways.pop()
                    line = {(a, b) for a, b, _, _ in touch}
                    if line in walls(base, i, j) and {(a + i, b + j) for a, b in line} in walls(h, -i, -j):
                        found.add(min(tuple(sorted(v)) for v in views(base | h)))
    return len(found)


def check(p=((0, 0), (1, 0), (0, 1), (1, 1), (0, 2))):
    base, found = frozenset(p), []
    edges = lambda s: sum((a + i, b + j) not in s for a, b in s for i, j in STEP)
    for g in views(base):
        for i, j in STEP:
            for one in walls(base, i, j):
                for two in walls(g, -i, -j):
                    if len(one) == len(two):
                        (a, b), (c, e) = min(one), min(two)
                        h = {(u + a + i - c, v + b + j - e) for u, v in g}
                        both = base | h
                        if len(both) == 2 * len(base) and edges(both) == 2 * edges(base) - 2 * len(one):
                            if not any(both in [frozenset(v) for v in f] for f in found) and not any(shift(both) in f for f in found):
                                found.append(views(both))
    return len(found)

