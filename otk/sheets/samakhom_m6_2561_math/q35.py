"""ข้อ 35 — with g(t) = 1 + 2 cos t + 2 cos 2t each factor is g(2t)/g(t), so the product is g(2π)/g(π/2ⁿ) → 5/5 = 1.

``t`` is the last angle, π. ``check`` multiplies 40 factors."""
import math

PARAMS = {'t': math.pi}
ANSWER = 1
VARIANTS = [{'t': math.pi / 3}, {'t': 1}, {'t': 2.5}]


def solve(t):
    return (1 + 2 * math.cos(2 * t) + 2 * math.cos(4 * t)) / 5


def check(t):
    out = 1
    for k in range(40):
        a = t / 2 ** k
        out *= 1 - 2 * math.cos(a) + 2 * math.cos(2 * a)
    return out
