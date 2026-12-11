"""ข้อ 6 — 27^(log₃ 2) = 2³ = 8, so x + 8 = 10 and x = 2.

log(x + (3ᵉ)^(log₃ m)) = r (base 10). ``check`` evaluates the power in floating point."""
import math

PARAMS = {'e': 3, 'm': 2, 'r': 1}
ANSWER = 2
TOL = 1e-9
VARIANTS = [{'e': 2, 'm': 3, 'r': 2}, {'e': 4, 'r': 2}, {'e': 1, 'm': 5}]


def solve(e=3, m=2, r=1):
    return 10 ** r - m ** e


def check(e=3, m=2, r=1):
    inner = (3 ** e) ** (math.log(m) / math.log(3))
    return 10 ** r - inner
