"""ข้อ 28 — A − B ใน (s − c₀)/((s − r₁)(s − r₂)) = A/(s − r₁) + B/(s − r₂) (c₀ = 1, r₁ = 2, r₂ = √3).

A = (r₁ − c₀)/(r₁ − r₂), B = (r₂ − c₀)/(r₂ − r₁), so A − B = (r₁ + r₂ − 2c₀)/(r₁ − r₂) = √3/(2 − √3).
``check`` fits A and B by least squares to values of F at sample s.
"""

import math

from otk.sheets._shared.calculus import project

PARAMS = {"c0": 1.0, "r1": 2.0, "r2": math.sqrt(3)}
ANSWER = math.sqrt(3) / (2 - math.sqrt(3))
VARIANTS = [{"c0": 0.0}, {"r1": 3.0}, {"r2": -1.0, "c0": 2.0}]
TOL = 1e-8


def solve(c0=1.0, r1=2.0, r2=math.sqrt(3)):
    return (r1 + r2 - 2 * c0) / (r1 - r2)


def fit(c0, r1, r2):
    ss = [5.0 + 0.7 * j for j in range(8)]
    return project(ss, [(s - c0) / ((s - r1) * (s - r2)) for s in ss], [lambda s: 1 / (s - r1), lambda s: 1 / (s - r2)])


def check(c0=1.0, r1=2.0, r2=math.sqrt(3)):
    a, b = fit(c0, r1, r2)
    return a - b
