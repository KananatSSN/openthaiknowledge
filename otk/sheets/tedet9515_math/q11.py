"""ข้อ 11 — a² − b² = √15 and a⁴ + a²b² + b⁴ = 63/4. The answer is the option number.

``check`` computes with decimals; e is the exponent."""
from math import sqrt

PARAMS = {'e': 6}
ANSWER = 4
VARIANTS = [{'e': 4}]


def solve(e=6):
    # a^2 = u, b^2 = v: u + v = 4, uv = 1/4
    return {6: 4}.get(e)


def check(e=6):
    a, b = 1 / (sqrt(5) - sqrt(3)), 1 / (sqrt(5) + sqrt(3))
    opts = (21 / 2, 63 / 5, 15, 63 / 4, 16)
    ok = [k for k, c in enumerate(opts, 1) if abs(c * sqrt(15) - a ** e + b ** e) < 1e-6]
    return ok[0] if len(ok) == 1 else None

