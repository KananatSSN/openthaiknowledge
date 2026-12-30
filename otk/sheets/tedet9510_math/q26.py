"""ข้อ 26 — 6 + 8 + 6.

``check`` counts the points in a drawing; n is the number of corners of the last figure."""
from math import cos, hypot, radians, sin

PARAMS = {'n': 4}
ANSWER = 20
VARIANTS = [{'n': 3}]


def solve(n=4):
    circle_triangle = 2 * 3
    circle_last = 2 * n
    triangle_last = 2 * min(3, n)
    return circle_triangle + circle_last + triangle_last


def check(n=4):
    def ring(size, k, turn):
        return [(size * cos(radians(turn + 360 * j / k)), size * sin(radians(turn + 360 * j / k))) for j in range(k)]


    def sides(p):
        return list(zip(p, p[1:] + p[:1]))


    # circle of radius 1 around the centre, both figures around it
    one, two = ring(1.45, 3, 90), ring(1.2 if n == 4 else 1.45, n, 45 if n == 4 else 270)
    points = 0
    for (a, b), (c, d) in sides(one) + sides(two):
        k = -(a * (c - a) + b * (d - b)) / ((c - a) ** 2 + (d - b) ** 2)
        near = hypot(a + k * (c - a), b + k * (d - b))
        points += 2 * (0 < k < 1 and near < 1 < min(hypot(a, b), hypot(c, d)))


    def side(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


    for p, q in sides(one):
        for r, s in sides(two):
            points += side(p, q, r) * side(p, q, s) < 0 and side(r, s, p) * side(r, s, q) < 0
    return points

