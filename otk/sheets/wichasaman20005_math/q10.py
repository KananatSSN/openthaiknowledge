"""ข้อ 10 — (1 + 2n)/n → 2, so the limit L satisfies L = √(2 + L): L² − L − 2 = 0 and L = 2.

aₙ = √((q + pn)/n + aₙ). ``check`` solves for aₙ itself at a huge n (aₙ is the positive root of a² − a − (q + pn)/n)."""
import math

PARAMS = {'p': 2, 'q': 1}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'p': 6}, {'p': 12, 'q': 5}, {'p': 1}]


def solve(p=2, q=1):
    return (1 + math.sqrt(1 + 4 * p)) / 2


def check(p=2, q=1):
    n = 10 ** 9
    k = (q + p * n) / n
    a = 1.0
    for _ in range(200):            # fixed-point iteration a ← √(k + a)
        a = math.sqrt(k + a)
    return a
