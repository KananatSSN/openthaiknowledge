"""ข้อ 40 — (8c − 1)(c − 8) = 0 gives cos 2θ = ⅛ and cos θ = ¾. The value is 80(cos 2θ − cos 3θ) = 80(⅛ + 9/16) = 55.

The equation is k cos 2θ + k sec 2θ = k² + 1. ``check`` finds θ by bisection."""
import math

PARAMS = {'k': 8, 'w': 160}
ANSWER = 55
TOL = 1e-7
VARIANTS = [{'k': 2}, {'k': 7, 'w': 49}, {'k': 32, 'w': 1024}]


def solve(k, w):
    c = math.sqrt((1 + 1 / k) / 2)
    return w / 2 * (1 / k - (4 * c ** 3 - 3 * c))


def check(k, w):
    g = lambda t: k * math.cos(2 * t) + k / math.cos(2 * t) - k * k - 1          # increasing for 0 < 2θ < 90°
    lo, hi = 0.0, math.pi / 4 - 1e-9
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if g(t) < 0 else (lo, t)
    return w * math.sin(lo / 2) * math.sin(5 * lo / 2)
