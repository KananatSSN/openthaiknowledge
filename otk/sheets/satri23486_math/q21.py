"""ข้อ 21 — joining the i-th nail on AB to the (n + 1 − i)-th on AD, every two segments cross: C(n, 2) points. C(n, 2) = 1275 gives
n = 51.

The answer is the nails per side. ``check`` draws the segments and tests every pair for a crossing."""

PARAMS = {'points': 1275}
ANSWER = 51
VARIANTS = [{'points': 3}, {'points': 190}, {'points': 435}]


def solve(points=1275):
    n = 2
    while n * (n - 1) // 2 < points:
        n += 1
    return n if n * (n - 1) // 2 == points else None


def check(points=1275):
    def cross(p, q, r, s):
        o = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return o(p, q, r) * o(p, q, s) < 0 and o(r, s, p) * o(r, s, q) < 0
    n = 1
    while True:
        n += 1
        segs = [((i, 0), (0, n + 1 - i)) for i in range(1, n + 1)]
        cnt = sum(1 for i in range(n) for j in range(i + 1, n) if cross(*segs[i], *segs[j]))
        if cnt == points:
            return n
        if cnt > points:
            return None
