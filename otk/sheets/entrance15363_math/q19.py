"""ข้อ 19 — the diagonals share their middle, so a = −4; the line through (−3/2, −1/2) with slope 5/3 is 5x − 3y + 6 = 0.

``check`` tests which option's points are equally far from A and C."""
PARAMS = {'b': (-5, -4), 'c': (1, -2), 'd': (2, 3)}
ANSWER = '5, -3, 6'
VARIANTS = [{'d': (6, 3)}, {'d': (8, -1)}]


def _shrink(p, q, r):
    from_ = [abs(int(2 * v)) for v in (p, q, r) if v]
    k = next(k for k in range(max(from_), 0, -1) if all(v % k == 0 for v in from_))
    s = 1 if p > 0 else -1
    return ', '.join(str(int(2 * v) * s // k) for v in (p, q, r))


def solve(b=(-5, -4), c=(1, -2), d=(2, 3)):
    a = b[0] + d[0] - c[0], b[1] + d[1] - c[1]
    p, q = c[0] - a[0], c[1] - a[1]
    mid = (b[0] + d[0]) / 2, (b[1] + d[1]) / 2
    return _shrink(p, q, -(p * mid[0] + q * mid[1]))


def check(b=(-5, -4), c=(1, -2), d=(2, 3)):
    a = next((x, y) for x in range(-30, 31) for y in range(-30, 31)
             if (b[0] - x, b[1] - y) == (c[0] - d[0], c[1] - d[1]))
    # |P − A|² − |P − C|² = 0 written out
    return _shrink(2 * (c[0] - a[0]), 2 * (c[1] - a[1]), a[0] ** 2 + a[1] ** 2 - c[0] ** 2 - c[1] ** 2)
