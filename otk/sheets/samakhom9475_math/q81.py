"""ข้อ 81 — z = i·cis(−θ), so z² = cis θ becomes cis 3θ = −1: θ = π/3, π, 5π/3, three members.

``check`` tests angles in steps of π/60; k is the power of z."""
from math import cos, pi, sin

PARAMS = {'k': 2}
ANSWER = 3
VARIANTS = [{'k': 4}]


def solve(k=2):
    # cis((k + 1)θ) = iᵏ has k + 1 solutions in one turn
    return k + 1


def check(k=2):
    A = set()
    for n in range(121):
        t = n * pi / 60
        z = complex(sin(t), cos(t))
        if abs(z ** k - complex(cos(t), sin(t))) < 1e-9:
            A.add((round(z.real, 6), round(z.imag, 6)))
    return len(A)
