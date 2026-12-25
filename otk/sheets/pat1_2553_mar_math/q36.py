"""ข้อ 36 — each term is 1/√k − 1/√(k + 1), so Sₙ → 1.

The sum starts at k = ``m``. ``check`` adds 20000 terms and the size of the rest."""
import math

PARAMS = {'m': 1}
ANSWER = 1
TOL = 1e-6
VARIANTS = [{'m': 4}, {'m': 2}, {'m': 25}]


def solve(m):
    return 1 / math.sqrt(m)


def check(m):
    N = 20000
    total = math.fsum(1 / (math.sqrt(k) * (k + 1) + k * math.sqrt(k + 1)) for k in range(m, N))
    return total + 1 / math.sqrt(N)                       # the rest is about ∫ dx/(2x√x)
