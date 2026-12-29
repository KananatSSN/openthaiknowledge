"""ข้อ 36 — x = 1 cuts the parabola at (1, 2) and (1, −2), so there are two tangents, y − 2 = x − 1 and y + 2 = −(x − 1): if L is not one, it is the other.

``check`` finds the tangents by a double root and tests the statements for every L."""
PARAMS = {'upper': False}                       # only the upper half of the parabola
ANSWER = '4'
VARIANTS = [{'upper': True}]


def solve(upper=False):
    return '1, 4' if upper else '4'


def check(upper=False):
    L = []
    for y0 in (2,) if upper else (2, -2):
        for k in range(-40, 41):
            m = k / 8
            if m:                               # y = y0 + m(x − 1) in y² = 4x
                b, c = 2 * m * (y0 - m) - 4, (y0 - m) ** 2
                if b * b - 4 * m * m * c == 0:
                    L.append((y0, m))
    first, second = (2, 1), (-2, -1)
    t = (all(v == first for v in L), all(v == second for v in L), all(v not in (first, second) for v in L),
         all(v == first or v == second for v in L), not L)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
