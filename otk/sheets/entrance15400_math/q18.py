"""ข้อ 18 — y = x² + x is a parabola. The major axis in 1 is the Y axis itself, steep lines miss the hyperbola in 2,
and its vertices are (±p, 0).

``check`` tests points."""
PARAMS = {'e': 0}                               # statement 4: x² + x − y + ey² = 0
ANSWER = '4'
VARIANTS = [{'e': 1}]


def solve(e=0):
    return '4' if e == 0 else 'ไม่มี'


def check(e=0):
    ends = ((0, 5), (0, -5))                    # the points of the ellipse furthest from its centre
    one = any(x != 0 for x, y in ends)          # a line parallel to the Y axis and different from it
    two = all(any(x * x - (m * x) ** 2 >= 1 for x in range(-99, 100)) for m in (0, 0.5, 2, 5))      # a = b = 1
    three = 0 / 4 - 2 ** 2 / 9 == 1             # (0, p) with p = 2, q = 3
    P = [(x, x * x + x) for x in (-3, -1, 0, 2, 5)]
    return ', '.join(str(i) for i, v in enumerate((one, two, three, all(x * x + x - y + e * y * y == 0 for x, y in P)), 1) if v) or 'ไม่มี'
