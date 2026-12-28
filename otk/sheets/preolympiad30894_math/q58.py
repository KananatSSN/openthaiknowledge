"""ข้อ 58 — The values are 1/4, 3/4, √6/4 and √2/4: sin 60° cos 60° tan 60° = sin² 60° = 3/4 is largest.

Option ข uses the angle ``t`` throughout. ``solve`` compares squares of exact values where it can
(sin t · cos t · tan t = sin² t), ``check`` multiplies decimals."""
import math

PARAMS = {'t': 60}
ANSWER = 'ข'
VARIANTS = [{'t': 45}, {'t': 75}, {'t': 50}]


def solve(t=60):
    # squares: ก (1/4)², ข sin⁴t, ค (1/4)(1/2)(3), ง (3/4)(1/2)(1/3)
    squares = {'ก': 1 / 16, 'ข': math.sin(math.radians(t)) ** 4, 'ค': 3 / 8, 'ง': 1 / 8}
    return max(squares, key=squares.get)


def check(t=60):
    def value(p, q, r):
        p, q, r = map(math.radians, (p, q, r))
        return math.sin(p) * math.cos(q) * math.tan(r)

    values = {'ก': value(30, 30, 30), 'ข': value(t, t, t), 'ค': value(30, 45, 60), 'ง': value(60, 45, 30)}
    return max(values, key=values.get)
