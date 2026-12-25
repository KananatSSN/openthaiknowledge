"""ข้อ 21 — the sum is (π/2 + u − v)(π/2 − u + v) = π²/4 − (u − v)² with u = arcsin x, v = arcsin y; |u − v| goes from 0 to π: π².

``low`` = −1 is the smallest x and y. ``check`` tries a grid of angles in the printed sum."""
import math

PARAMS = {'low': -1}
ANSWER = math.pi ** 2
VARIANTS = [{'low': 0}, {'low': -0.5}, {'low': 0.3}]


def solve(low):
    return (math.pi / 2 - math.asin(low)) ** 2


def check(low):
    a = math.asin(low)
    X = [math.sin(a + (math.pi / 2 - a) * k / 100) for k in range(101)]
    P = [(math.asin(x), math.acos(x)) for x in X]
    V = [s * c + c * d + s * t + t * d for s, c in P for t, d in P]
    return max(V) - min(V)
