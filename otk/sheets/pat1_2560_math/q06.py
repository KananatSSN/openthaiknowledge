"""ข้อ 6 — w⃗ = u⃗ − v⃗ gives 1 = 2 + 3 − 2√6 cos θ, so cos θ = 2/√6 and sin θ = √3/3.

u2 and v2 are |u⃗|² and |v⃗|² when |w⃗| = 1. ``check`` takes the area of the triangle by Heron's formula."""
import math

PARAMS = {'u2': 2, 'v2': 3}
ANSWER = math.sqrt(3) / 3
VARIANTS = [{'u2': 1, 'v2': 1}, {'u2': 3, 'v2': 4}, {'u2': 5, 'v2': 4}]


def solve(u2, v2):
    return math.sqrt(1 - (u2 + v2 - 1) ** 2 / (4 * u2 * v2))


def check(u2, v2):
    u, v, w = math.sqrt(u2), math.sqrt(v2), 1.0
    s = (u + v + w) / 2
    return 2 * math.sqrt(s * (s - u) * (s - v) * (s - w)) / (u * v)
