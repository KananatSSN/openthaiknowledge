"""ข้อ 15 — g(t) = 6t + 6 + c; f − g vanishes at 1 and 2, and f(1) = g(1) = 4; g⁻¹(16) then goes into f.

``check`` eliminates a, b, c in fractions and solves g(t) = 16."""
from fractions import Fraction as F

PARAMS = {'m': 6, 's': 8, 'v': 16}
ANSWER = 20
VARIANTS = [{'v': 10}, {'m': 3, 's': 4, 'v': 8}]


def solve(m=6, s=8, v=16):
    t = 1 + (v - F(s, 2)) / m           # g rises by m for each unit from g(1) = s/2
    return m * (t - 1) + F(s, 2) + F(m, 3) * (t - 1) * (t - 2)


def check(m=6, s=8, v=16):
    a = F(m, 3)                         # f(2) − f(1) = 3a = g(2) − g(1) = m
    c = F(s, 2) - 2 * m                 # g(1) = 6·2 + c
    b = F(s, 2) - a
    x = (v - c) / m - 1                 # g(x) = m(x + 1) + c
    return a * x * x + b
