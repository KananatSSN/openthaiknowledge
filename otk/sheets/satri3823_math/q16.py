"""ข้อ 16 — the outer square has side 8 (64) and the inner one diagonal 8 (32): 32 more.

The answer is the difference. ``check`` places the squares in coordinates."""

PARAMS = {'r': 4}
ANSWER = 32
VARIANTS = [{'r': 5}, {'r': 7}, {'r': 10}]


def solve(r=4):
    return (2 * r) ** 2 - 2 * r * r


def check(r=4):
    import math
    inner = [(r * math.cos(k * math.pi / 2), r * math.sin(k * math.pi / 2)) for k in range(4)]
    side = math.dist(inner[0], inner[1])
    v = (2 * r) ** 2 - side * side
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
