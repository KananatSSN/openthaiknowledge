"""ข้อ 18 — c = b and b² = 4c give b = 4: y = (x + 2)², which passes through (−1, 1).

``check`` searches b and tests the points; m is the factor of c = mb."""
PARAMS = {'m': 1}
ANSWER = (-1, 1)
VARIANTS = [{'m': 0.25}]


def solve(m=1):
    # double root −2m, so y = (x + 2m)²
    good = [p for p in ((-3, 3), (-1, 1), (1, 1), (2, 2), (3, 3)) if (p[0] + 2 * m) ** 2 == p[1]]
    return good[0] if good else 'ไม่มี'


def check(m=1):
    b, = [k / 4 for k in range(1, 100) if k * k / 16 == 4 * m * k / 4]
    good = [(x, y) for x, y in ((-3, 3), (-1, 1), (1, 1), (2, 2), (3, 3)) if x * x + b * x + m * b == y]
    return good[0] if good else 'ไม่มี'
