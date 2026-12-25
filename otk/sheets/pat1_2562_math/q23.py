"""ข้อ 23 — |a⃗ + b⃗|² = 2 + 2 cos θ = 1 gives θ = 120°, so |a⃗ × b⃗| = √3/2.

``s`` is |a⃗ + b⃗|. ``check`` turns b⃗ until the sum has that length and takes the cross product by components."""
import math

PARAMS = {'s': 1}
ANSWER = math.sqrt(3) / 2
VARIANTS = [{'s': 1.5}, {'s': 0.5}, {'s': math.sqrt(2)}]


def solve(s):
    c = (s * s - 2) / 2
    return math.sqrt(1 - c * c)


def check(s):
    lo, hi = 0.0, math.pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.hypot(1 + math.cos(t), math.sin(t)) > s else (lo, t)
    return abs(1 * math.sin(lo) - 0 * math.cos(lo))
