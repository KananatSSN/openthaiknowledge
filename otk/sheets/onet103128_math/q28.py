"""ข้อ 28 — (2 cos θ − 1)(cos θ + 1) = 0, and only cos θ = 1/2 fits 0 ≤ θ ≤ 90°: 60°.

``check`` tries whole degrees."""
import math

PARAMS = {'a': 2, 'b': 1, 'c': 1}
ANSWER = 60
VARIANTS = [{'b': 0}, {'a': 4, 'b': 0, 'c': 3}]


def solve(a=2, b=1, c=1):
    return math.degrees(math.acos((-b + math.sqrt(b * b + 4 * a * c)) / (2 * a)))


def check(a=2, b=1, c=1):
    def f(d):
        cos = math.cos(math.radians(d))
        return a * cos * cos + b * cos - c
    return next(d for d in range(91) if abs(f(d)) < 1e-9)
