"""ข้อ 1.10 — ∫_a^∞ dx/x² = 1/a (a = 1/3): 3.

The answer is 1/a. ``check`` integrates by Gauss quadrature over [a, a·4²⁰] in pieces growing by 4, and adds the tail 1/R.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1 / 3}
ANSWER = 3.0
VARIANTS = [{"a": 1.0}, {"a": 0.5}, {"a": 4.0}]
TOL = 1e-9


def solve(a=1 / 3):
    return 1 / a


def check(a=1 / 3):
    edges = [a * 4 ** i for i in range(21)]
    return sum(gauss(lambda x: 1 / (x * x), lo, hi) for lo, hi in zip(edges, edges[1:])) + 1 / edges[-1]
