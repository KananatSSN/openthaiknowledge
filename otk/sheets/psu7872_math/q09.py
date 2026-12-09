"""ข้อ 9 — in 4 cm squares: the 16 × 7 rectangle (46), its divider (7), the left roof's slopes (5 + 5), the right roof's top (10) and
slope (5): 78 squares, 312 cm = 3 m 12 cm.

The answer is the length in cm. ``solve`` adds the parts; ``check`` lists the segments in coordinates, drops shared ones and
measures."""

PARAMS = {'cell': 4, 'w': 16, 'h': 7, 'div': 6, 'rh': 4, 'top': 10}
ANSWER = 312.0
VARIANTS = [{'cell': 5}, {'top': 9}, {'w': 18, 'top': 12}]
TOL = 1e-9


def solve(cell=4, w=16, h=7, div=6, rh=4, top=10):
    import math
    half = div / 2
    return cell * (2 * (w + h) + h + 2 * math.hypot(half, rh) + top + math.hypot(w - half - top, rh))


def check(cell=4, w=16, h=7, div=6, rh=4, top=10):
    import math
    ax, ay = div / 2, h + rh
    segs = {((0, 0), (w, 0)), ((w, 0), (w, h)), ((0, h), (w, h)), ((0, 0), (0, h)), ((div, 0), (div, h)),
            ((0, h), (ax, ay)), ((div, h), (ax, ay)), ((ax, ay), (ax + top, ay)), ((ax + top, ay), (w, h))}
    segs = {tuple(sorted(s)) for s in segs}
    return cell * sum(math.dist(p, q) for p, q in segs)
