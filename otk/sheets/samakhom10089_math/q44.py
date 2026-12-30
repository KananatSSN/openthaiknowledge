"""ข้อ 44 — (x − 1)²/9 − (y + 2)²/16 = 1: centre (1, −2), focus (1, 2), so (x − 1)² = 16(y + 2): x² − 2x − 16y − 31 = 0.

``check`` expands the distance condition focus–directrix; k is the constant of H."""
from math import isqrt

PARAMS = {'k': 164}
ANSWER = 'x² − 2x − 16y − 31 = 0'
VARIANTS = [{'k': 101}]


def solve(k=164):
    # 16(x − 1)² − 9(y + 2)² = k − 20 and b² = (k − 20)/9
    b = isqrt((k - 20) // 9)
    assert 9 * b * b == k - 20
    return f'x² − 2x − {4 * b}y − {8 * b - 1} = 0'


def check(k=164):
    def h(x, y):
        return 16 * x * x - 32 * x - 9 * y * y - 36 * y - k
    # the centre is where the first differences vanish
    cx, cy = next((x, y) for x in range(-9, 10) for y in range(-9, 10) if h(x + 1, y) == h(x - 1, y) and h(x, y + 1) == h(x, y - 1))
    b = next(b for b in range(1, 50) if h(cx, cy + b) == 2 * h(cx, cy))
    # x² + y² terms of dist² to (cx, cy + b) minus (y − cy + b)²
    def g(x, y):
        return (x - cx) ** 2 + (y - cy - b) ** 2 - (y - cy + b) ** 2
    c = g(0, 0)
    q = (g(1, 0) - g(-1, 0)) // 2
    p = g(0, 1) - c
    return f'x² − {-q}x − {-p}y − {-c} = 0'
