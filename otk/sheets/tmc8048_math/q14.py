"""ข้อ 14 — (p − q)² = (p + q)² − 4pq = b² − 4c.

``check`` builds equations from roots and compares the options; s is the sign before c in the equation."""
from math import sqrt

PARAMS = {'s': 1}
ANSWER = '√(b² − 4c)'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '√(b² − 4c)' if s > 0 else '√(b² + 4c)'


def check(s=1):
    options = {'b² − 4c': lambda b, c: b * b - 4 * c, 'b² − 2c': lambda b, c: b * b - 2 * c, '√(b² − 4c)': lambda b, c: sqrt(max(b * b - 4 * c, 0)),
               '√(b² + 4c)': lambda b, c: sqrt(max(b * b + 4 * c, 0)), '√(b² − 2c)': lambda b, c: sqrt(max(b * b - 2 * c, 0))}
    pairs = [(p, q) for p in range(-5, 6) for q in range(-5, p + 1)]
    return ', '.join(k for k, f in options.items() if all(abs(f(p + q, s * p * q) - (p - q)) < 1e-9 for p, q in pairs))
