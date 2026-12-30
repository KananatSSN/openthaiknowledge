"""ข้อ 16 — All three factors lie in one plane, so their triple product is 0.

``check`` computes with vectors of a slanted plane; lift moves c out of the plane."""
PARAMS = {'lift': 0}
ANSWER = 0
VARIANTS = [{'lift': 1}]


def solve(lift=0):
    # the new vectors have the determinant 5³ − 1 = 124 over t, m, c, and t · (m × c) = 3 · lift
    return 124 * 3 * lift


def check(lift=0):
    p, q = (1, 0, 2), (0, 1, -1)

    def mix(a, b):
        return tuple(a * x + b * y for x, y in zip(p, q))
    t, m, c = mix(1, 1), mix(-1, 2), mix(3, 4)
    c = (c[0], c[1], c[2] + lift)

    def less(a, b):
        return tuple(5 * x - y for x, y in zip(a, b))
    u, v, w = less(t, m), less(m, c), less(c, t)
    cross = (v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0])
    return sum(x * y for x, y in zip(u, cross))
