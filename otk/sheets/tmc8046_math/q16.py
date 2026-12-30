"""ข้อ 16 — The two triangles on the left have the bases AF together and the height from B and E to AF, the two on the right the same with CD; the
heights add up to 10: 10 · 10/2 = 50.

``check`` uses coordinates; side is the 10."""
PARAMS = {'side': 10}
ANSWER = 50
TOL = 1e-9
VARIANTS = [{'side': 12}]


def solve(side=10):
    return side * side / 2


def check(side=10):
    # A(0, s), C(s, s), D(s, 0), F(0, 0); B above and E below on one vertical line; P on AF, Q on CD
    s, x = side, 0.37 * side
    b, e, p, q = (x, 1.4 * s), (x, -0.3 * s), (0, 0.7 * s), (s, 0.45 * s)

    def area(u, v, w):
        return abs((v[0] - u[0]) * (w[1] - u[1]) - (v[1] - u[1]) * (w[0] - u[0])) / 2
    return area((0, s), b, p) + area((0, 0), e, p) + area((s, s), b, q) + area((s, 0), e, q)

