"""ข้อ 20 — let u = log x > 0: u(9 − 2u) ≥ 10 gives 2 ≤ u ≤ 5/2, so ab = 10^(5/2 + 2).

``check`` walks u over a fine grid with the inequality as printed. The answer is log₁₀(ab), the power of 10."""
from math import log10, sqrt

PARAMS = {'k': 9, 'right': 1}
ANSWER = 4.5
VARIANTS = [{'k': 7, 'right': 0.6989700043360189}, {'k': 11, 'right': 1.0791812460476249}]


def solve(k=9, right=1):
    c = 10 ** right                     # 2u² − ku + c ≤ 0
    s = sqrt(k * k - 8 * c)
    return (k - s) / 4 + (k + s) / 4


def check(k=9, right=1):
    inside = [i for i in range(1, 500 * k) if log10(i / 1000) + log10(k - 2 * i / 1000) >= right - 1e-12]
    return round((inside[0] + inside[-1]) / 1000, 6)
