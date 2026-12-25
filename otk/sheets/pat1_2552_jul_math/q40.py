"""ข้อ 40 — Σr² = 10(5 + 3²) = 140, so the areas add to 140π.

``mean`` and ``var`` are the 3 and 5. ``check`` builds ten such radii."""
import math

PARAMS = {'mean': 3, 'var': 5}
ANSWER = 140 * math.pi
VARIANTS = [{'var': 0}, {'mean': 10}, {'mean': 4, 'var': 2}]


def solve(mean, var):
    return 10 * (var + mean * mean) * math.pi


def check(mean, var):
    s = math.sqrt(var)
    return math.fsum(math.pi * (mean + k * s) ** 2 for k in [1, -1] * 5)
