"""ข้อ 10 — cos(π/3 + nπ) = (−1)ⁿ/2, so the nth term is ((−1)ⁿ/2)ⁿ = (−1/2)ⁿ (as (−1)^(n²) = (−1)ⁿ): the sum is
1/(1 + 1/2) = 2/3.

The answer is Σ cosⁿ(θ + nπ). ``solve`` uses the geometric sum 1/(1 + cos θ); ``check`` adds the terms."""

import math

PARAMS = {'deg': 60}
ANSWER = 2 / 3
VARIANTS = [{'deg': 45}, {'deg': 120}, {'deg': 30}]


def solve(deg=60):
    return 1 / (1 + math.cos(math.radians(deg)))


def check(deg=60):
    t = math.radians(deg)
    return sum(math.cos(t + n * math.pi) ** n for n in range(4000))
