"""ข้อ 100 — A, D and C lie on a circle about B, so ∠ACD is half of ∠ABD: 35°.

``check`` places the points."""
import math

PARAMS = {'abd': 70}
ANSWER = 35
VARIANTS = [{'abd': 50}, {'abd': 84}, {'abd': 36}]


def solve(abd=70):
    return abd / 2


def check(abd=70):
    dbc = 30                                     # any angle does
    A, D, C = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in (dbc + abd, dbc, 0)]
    u, v = (A[0] - C[0], A[1] - C[1]), (D[0] - C[0], D[1] - C[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))
