"""ข้อ 16 — 10 × 12 × 5 = 600 m³ (option 2).

The answer is the volume. The item asks for the number sentence; the answer records its value. ``check`` counts unit cubes."""

PARAMS = {'w': 10, 'ln': 12, 'h': 5}
ANSWER = 600
VARIANTS = [{'h': 3}, {'w': 6}, {'w': 4, 'ln': 7, 'h': 9}]


def solve(w=10, ln=12, h=5):
    return w * ln * h


def check(w=10, ln=12, h=5):
    return sum(1 for _ in range(w) for _ in range(ln) for _ in range(h))
