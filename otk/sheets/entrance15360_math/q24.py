"""ข้อ 24 — (tan² φ − 1)/(tan² φ + 1) = −cos 2φ, and φ = π/4 − θ makes it −sin 2θ; sin 2θ = −3/5, cos 2θ = 4/5, cos² θ = 9/10.

``check`` halves the interval of θ on the equation as printed."""
from math import cos, pi, sqrt, tan

PARAMS = {'v': 0.6}
ANSWER = 0.9
VARIANTS = [{'v': -0.28}, {'v': 0.96}]


def solve(v=0.6):
    return (1 + sqrt(1 - v * v)) / 2


def check(v=0.6):
    def f(t):
        q = tan(pi / 4 - t) ** 2
        return (q - 1) / (q + 1)
    lo, hi = -pi / 4 + 1e-9, pi / 4
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > v else (lo, mid)
    return cos(lo) ** 2
