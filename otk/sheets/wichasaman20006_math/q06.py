"""ข้อ 6 — 3^(log₃ 16) = 16, so log₂ 16 = 4.

log_b(c^(log_c N)). ``check`` evaluates the inner power numerically first."""
import math

PARAMS = {'b': 2, 'c': 3, 'N': 16}
ANSWER = 4
TOL = 1e-9
VARIANTS = [{'N': 32}, {'b': 4, 'N': 8}, {'c': 5, 'N': 64}]


def solve(b=2, c=3, N=16):
    return math.log(N) / math.log(b)


def check(b=2, c=3, N=16):
    inner = c ** (math.log10(N) / math.log10(c))
    return math.log2(inner) / math.log2(b)
