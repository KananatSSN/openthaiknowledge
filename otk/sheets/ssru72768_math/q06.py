"""ข้อ 6 — |aₙ − aₘ| < 1/k for every k once n, m ≥ N forces aₙ = aₘ: the sequence is eventually constant, hence Cauchy and convergent
(to a_N).

A proof item; the answer records the limit for aₙ = sin n (n < N) and aₙ = c (n ≥ N) ((N, c) = (3, 2.5)). ``solve`` returns the
eventual value; ``check`` confirms the hypothesis for k up to 10⁶ on n, m ∈ [N, N + 50] and evaluates a far term.
"""

import math

PARAMS = {"N": 3, "c": 2.5}
ANSWER = 2.5
VARIANTS = [{"N": 1}, {"c": -4.0}, {"N": 10, "c": 0.0}]
NOTE = "A proof; recorded as the limit of one sequence meeting the hypothesis."


def _a(n, N, c):
    return math.sin(n) if n < N else c


def solve(N=3, c=2.5):
    return c


def check(N=3, c=2.5):
    window = range(N, N + 51)
    gap = max(abs(_a(n, N, c) - _a(m, N, c)) for n in window for m in window)
    if not gap < 1 / 10 ** 6:
        return None
    return _a(10 ** 9, N, c)
