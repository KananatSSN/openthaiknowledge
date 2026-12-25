"""ข้อ 12 — the greatest value is √π (both angles π/4) and the least √(π/2), so a = 1 − 1/√2 and 4a − 2a² = 1.

``low`` and ``high`` are the ends of [0, 1]. ``check`` samples f."""
import math

PARAMS = {'low': 0, 'high': 1}
ANSWER = 1
TOL = 1e-6
VARIANTS = [{'high': 0.5}, {'low': 0.25, 'high': 0.75}, {'low': 0.8, 'high': 0.9}]


def solve(low, high):
    # with u = arcsin x the square of f is π/2 + 2√(u(π/2 − u)), one-way on each side of π/4
    f = lambda u: math.sqrt(math.pi / 2 + 2 * math.sqrt(u * (math.pi / 2 - u)))
    ends = [f(math.asin(low)), f(math.asin(high))]
    top = math.sqrt(math.pi) if low < math.sqrt(0.5) < high else max(ends)
    a = (top - min(ends)) / math.sqrt(math.pi)
    return 4 * a - 2 * a * a


def check(low, high):
    V = [math.sqrt(math.acos(x)) + math.sqrt(math.asin(x)) for x in (low + (high - low) * k / 20000 for k in range(20001))]
    a = (max(V) - min(V)) / math.sqrt(math.pi)
    return 4 * a - 2 * a * a
