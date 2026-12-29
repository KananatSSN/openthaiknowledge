"""ข้อ 5 — take the dot product of u + mv − kw = 0 with u: |u|² = k u·w, so |w| cos θ = |u|/k.

``check`` picks a v at right angles to u and works out w."""
from math import hypot

PARAMS = {'u': (3, 4), 'm': 5, 'k': 2}
ANSWER = 2.5
VARIANTS = [{'u': (5, 12)}, {'k': 4}]


def solve(u=(3, 4), m=5, k=2):
    return hypot(*u) / k


def check(u=(3, 4), m=5, k=2):
    v = (-0.7 * u[1], 0.7 * u[0])
    w = ((u[0] + m * v[0]) / k, (u[1] + m * v[1]) / k)
    return (u[0] * w[0] + u[1] * w[1]) / hypot(*u)
