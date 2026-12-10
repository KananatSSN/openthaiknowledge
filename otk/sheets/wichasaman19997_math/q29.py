"""ข้อ 29 — the arguments differ by π/4, so |z₁ − z₂|² = 2 + 9 − 2·√2·3·cos(π/4) = 5 and |z₁ − z₂| = √5.

The answer is |z₁ − z₂|. ``solve`` uses the law of cosines; ``check`` subtracts in rectangular form."""

import cmath
import math

PARAMS = {'r1': math.sqrt(2), 't1': 1, 'r2': 3, 't2': 3}     # angles in units of π/8
ANSWER = math.sqrt(5)
VARIANTS = [{'t2': 5}, {'r1': 2, 'r2': 2}, {'r1': 1, 't1': 0, 'r2': 4, 't2': 8}]


def solve(r1=math.sqrt(2), t1=1, r2=3, t2=3):
    return math.sqrt(r1 * r1 + r2 * r2 - 2 * r1 * r2 * math.cos((t2 - t1) * math.pi / 8))


def check(r1=math.sqrt(2), t1=1, r2=3, t2=3):
    return abs(cmath.rect(r1, t1 * math.pi / 8) - cmath.rect(r2, t2 * math.pi / 8))
