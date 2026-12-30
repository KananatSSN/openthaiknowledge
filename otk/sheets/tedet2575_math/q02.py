"""ข้อ 2 — a − b > 0 and ab + b < 0.

``check`` tests many points; k is the quadrant of P, 4 or 2."""
PARAMS = {'k': 4}
ANSWER = 4
VARIANTS = [{'k': 2}]


def solve(k=4):
    # quadrant 4: a > 0 > b; quadrant 2: a < 0 < b, where ab + b has no fixed sign unless a < -1
    return {4: 4, 2: 3}[k]


def check(k=4):
    sx, sy = {4: (1, -1), 2: (-1, 1)}[k]
    out = set()
    for i in range(5, 60):
        for j in range(1, 60):
            a, b = sx * i / 4, sy * j / 4
            u, v = a - b, a * b + b
            out.add((1 if v > 0 else 4) if u > 0 else (2 if v > 0 else 3))
    return out.pop() if len(out) == 1 else None

