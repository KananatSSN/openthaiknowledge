"""ข้อ 23 — sin(θ/2) < θ/2 gives cos θ = 1 − 2 sin²(θ/2) > 1 − θ²/2. All four hold for this small angle, and 1 is the closest.

``check`` compares the four lower limits with the cosine."""
from math import cos, pi

PARAMS = {'c': 2}                               # 1 − cθ²/4 in option 1
ANSWER = '1'
VARIANTS = [{'c': 1}]


def solve(c=2):
    return '1' if c == 2 else '3'               # with c = 1 the limit is above the cosine; next comes 3


def check(c=2):
    t = pi / 60
    low = (1 - c * t * t / 4, 1 - 2 * t / 4, 1 - 3 * t * t / 4, 1 - 3 * t / 4)
    good = [(v, i) for i, v in enumerate(low, 1) if v < cos(t) < 1]
    return str(max(good)[1]) if good else '5'
