"""ข้อ 25 — D = (3, 7), CA = (−6, −8) and DC = (4, 2): cos θ = −40/(10 · 2√5).

``check`` uses the cosine rule on the difference of the two vectors."""
from math import hypot

PARAMS = {'k': 3, 'part': 2}                    # AD/AB = part/k
ANSWER = -0.8944271909999159
VARIANTS = [{'part': 1}, {'part': 3}]


def solve(k=3, part=2):
    d = 1 + 3 * part / k, 1 + 9 * part / k
    u, v = (-6, -8), (7 - d[0], 9 - d[1])
    return (u[0] * v[0] + u[1] * v[1]) / (hypot(*u) * hypot(*v))


def check(k=3, part=2):
    d = (1 * (k - part) + 4 * part) / k, (1 * (k - part) + 10 * part) / k
    ca, dc = hypot(1 - 7, 1 - 9), hypot(7 - d[0], 9 - d[1])
    gap = hypot(-6 - (7 - d[0]), -8 - (9 - d[1]))
    return (ca ** 2 + dc ** 2 - gap ** 2) / (2 * ca * dc)
