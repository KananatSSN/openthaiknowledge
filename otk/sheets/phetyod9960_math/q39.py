"""ข้อ 39 — At π/4 the quotient rule gives (2 · √2 − 1 · 0)/2 = √2, and √8 · √2 = 4.

``check`` differentiates numerically."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'k': 8}
ANSWER = 4
VARIANTS = [{'k': 18}]
TOL = 1e-4


def solve(k=8):
    return sqrt(2 * k)


def check(k=8):
    def f(x):
        return tan(x) / (sin(x) + cos(x))
    h = 1e-5
    return sqrt(k) * (f(pi / 4 + h) - f(pi / 4 - h)) / (2 * h)
