"""ข้อ 26 — The cut looks the same after half a turn: 4 straight cuts and 5 with two bends.

``check`` compares the two pieces of every possible cut; s is the size of the paper in steps."""
import math

PARAMS = {'s': (4, 2)}
ANSWER = 9
VARIANTS = [{'s': (3, 2)}]


def side(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def cuts(w, h):
    # all cuts from edge to edge along segments between neighbouring dots, without crossing themselves
    dots = [(x, y) for x in range(w + 1) for y in range(h + 1)]
    inside = {(x, y) for x, y in dots if 0 < x < w and 0 < y < h}

    def free(path, new):
        for a, b in zip(path, path[1:-1]):
            c = path[-1]
            if side(a, b, c) * side(a, b, new) < 0 and side(c, new, a) * side(c, new, b) < 0:
                return False
        return True

    def grow(path):
        a = path[-1]
        for b in dots:
            if b in path or math.gcd(b[0] - a[0], b[1] - a[1]) != 1 or not free(path, b):
                continue
            if b in inside:
                yield from grow(path + [b])
            elif len(path) > 1 or not (a[0] == b[0] in (0, w) or a[1] == b[1] in (0, h)):
                if path[0] < b:
                    yield path + [b]
    for start in dots:
        if start not in inside:
            yield from grow([start])


def pieces(path, w, h):
    # both parts as polygons, counterclockwise
    round_ = lambda p: p[0] if p[1] == 0 else w + p[1] if p[0] == w else 2 * w + h - p[0] if p[1] == h else 2 * (w + h) - p[1]
    corners = [(0, 0), (w, 0), (w, h), (0, h)]
    out = []
    for way in (path, path[::-1]):
        start, stop = round_(way[-1]), round_(way[0])
        between = sorted((c for c in corners if 0 < (round_(c) - start) % (2 * (w + h)) < (stop - start) % (2 * (w + h))), key=lambda c: (round_(c) - start) % (2 * (w + h)))
        out.append(way + between)
    return out


def shape(points):
    # lengths and turns, the same for congruent polygons
    n = len(points)
    points = [p for k, p in enumerate(points) if side(points[k - 1], p, points[(k + 1) % n])]
    n, forms = len(points), []
    for line in (points, [(-x, y) for x, y in points[::-1]]):
        data = []
        for k in range(n):
            a, b, c = line[k - 1], line[k], line[(k + 1) % n]
            data.append(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2, side(a, b, c), (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1])))
        forms += [data[k:] + data[:k] for k in range(n)]
    return min(forms)


def kinds(paths, w, h):
    # cuts that can be turned or folded onto each other count once
    seen = set()
    for path in paths:
        lines = [(p, r) for p, r in zip(path, path[1:])]
        looks = []
        for u in (False, True):
            for v in (False, True):
                move = lambda p, u=u, v=v: (w - p[0] if u else p[0], h - p[1] if v else p[1])
                looks.append(tuple(sorted(tuple(sorted((move(p), move(r)))) for p, r in lines)))
        seen.add(min(looks))
    return len(seen)


def solve(s=(4, 2)):
    w, h = s
    turned = [p for p in cuts(w, h) if [(w - x, h - y) for x, y in p[::-1]] == p]
    return kinds(turned, w, h)


def check(s=(4, 2)):
    w, h = s
    fit = []
    for path in cuts(w, h):
        one, two = pieces(path, w, h)
        if shape(one) == shape(two):
            fit.append(path)
    return kinds(fit, w, h)

