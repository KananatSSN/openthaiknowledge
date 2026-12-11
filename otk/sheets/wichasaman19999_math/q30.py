"""ข้อ 30 — the angles step by π/3, so every 6 consecutive sines add to 0; 65 = 60 + 5, and the first five add to minus the
sixth: −sin(π/12 + 5π/3) = −sin(21π/12) = 1/√2.

The answer is Σ sin(a₁ + (n − 1)d) for n = 1 … N. ``solve`` uses sin(Nd/2) sin(a₁ + (N − 1)d/2)/sin(d/2);
``check`` adds the terms."""

import math

PARAMS = {'a1': math.pi / 12, 'd': math.pi / 3, 'N': 65}
ANSWER = 1 / math.sqrt(2)
VARIANTS = [{'N': 60}, {'N': 7}, {'a1': math.pi / 6, 'd': math.pi / 4, 'N': 13}]


def solve(a1=math.pi / 12, d=math.pi / 3, N=65):
    return math.sin(N * d / 2) * math.sin(a1 + (N - 1) * d / 2) / math.sin(d / 2)


def check(a1=math.pi / 12, d=math.pi / 3, N=65):
    return sum(math.sin(a1 + k * d) for k in range(N))
