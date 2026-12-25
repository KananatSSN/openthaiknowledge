"""ข้อ 31 — z³ = 1 and z² + z = −1: 2 − 1 + 3 = 4.

``k`` and ``c`` are the 2 and the last 3. ``check`` puts both roots in."""
import cmath
import math

PARAMS = {'k': 2, 'c': 3}
ANSWER = 4
VARIANTS = [{'k': 5}, {'c': 0}, {'k': -1, 'c': 10}]


def solve(k, c):
    return k - 1 + c


def check(k, c):
    v, w = (k * z ** 3 + z * z + z + c for z in (cmath.exp(2j * math.pi / 3), cmath.exp(-2j * math.pi / 3)))
    return v.real if abs(v - w) < 1e-9 and abs(v.imag) < 1e-9 else None
