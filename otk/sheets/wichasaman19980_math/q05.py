"""ข้อ 5 — u − v and v − u are opposite (180°); scaling keeps an angle, and u + v ⟂ u − v only if |u| = |v|.

The answer lists the true statements for the sample u, v (non-zero, |u| ≠ |v|).
``solve`` uses the algebraic conditions; ``check`` measures the angles."""
import math

PARAMS = {'u': (3, 1, 0), 'v': (1, 2, 2)}
ANSWER = 'ข'
VARIANTS = [{'u': (1, 0, 0), 'v': (0, 2, 0)}, {'u': (1, 1, 1), 'v': (2, 2, 2)}, {'v': (-1, 4, 5)}]


def solve(u=(3, 1, 0), v=(1, 2, 2)):
    dot = sum(a * b for a, b in zip(u, v))
    uu, vv = sum(a * a for a in u), sum(b * b for b in v)
    truth = {'ก': dot > 0 and dot * dot == uu * vv,       # θ = 3θ only at θ = 0
             'ข': u != v,
             'ค': uu == vv}                               # (u+v)·(u−v) = |u|² − |v|²
    return ', '.join(k for k, t in truth.items() if t)


def check(u=(3, 1, 0), v=(1, 2, 2)):
    def angle(p, q):
        c = sum(a * b for a, b in zip(p, q)) / (math.hypot(*p) * math.hypot(*q))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    plus = [a + b for a, b in zip(u, v)]
    minus = [a - b for a, b in zip(u, v)]
    truth = {
        'ก': abs(angle([3 * a for a in u], [3 * b for b in v]) - 3 * angle(u, v)) < 1e-4,
        'ข': abs(angle(minus, [-m for m in minus]) - 180) < 1e-4,
        'ค': abs(angle(plus, minus) - 90) < 1e-4,
    }
    return ', '.join(k for k, t in truth.items() if t)
