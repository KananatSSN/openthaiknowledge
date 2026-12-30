"""ข้อ 14 — From the front and from above the edge between the front part and the back part is at another place; from the side both look alike. The answer is the option number.

``check`` builds both solids from cubes and compares the depth of what is seen; low is the width of the low front part of B."""
PARAMS = {'low': 1}
ANSWER = 2
VARIANTS = [{'low': 0}]


def solve(low=1):
    # the views are fixed by where the front part ends: 4 cells in A, 2 + low in B
    return 2 if low else 4


def check(low=1):
    def solid(front):
        return {(x, y, z) for x in range(5) for y in (0, 1) for z in range(2 if x < 2 else 1) if y == 1 or x < front}

    def lines(depth):
        # the outline and the edges between places with different depths
        out = set()
        for (u, v), d in depth.items():
            for du, dv in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if depth.get((u + du, v + dv)) != d:
                    out.add((2 * u + du, 2 * v + dv))
        return out

    def views(s):
        f, r, t = {}, {}, {}
        for x, y, z in s:
            f[x, z] = min(f.get((x, z), 9), y)
            r[y, z] = max(r.get((y, z), -9), x)
            t[x, y] = max(t.get((x, y), -9), z)
        return [lines(v) for v in (f, r, t)]
    good = [k for k, (a, b) in enumerate(zip(views(solid(4)), views(solid(2 + low))), 1) if a == b]
    return good[0] if len(good) == 1 else 4 if not good else tuple(good)

