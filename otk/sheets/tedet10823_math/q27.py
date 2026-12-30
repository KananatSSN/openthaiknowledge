"""ข้อ 27 — (2x + y)² + (x − 1)² + (y + 2)² = 0, so x = 1 and y = −2.

``check`` searches the pairs; k is the 2 of 2a."""
PARAMS = {'k': 2}
ANSWER = 8
VARIANTS = [{'k': 5}]


def solve(k=2):
    return k + 6


def check(k=2):
    out = {k * a - 3 * b for a in range(-40, 41) for b in range(-40, 41) if 5 * a * a + 4 * a * b + 2 * b * b - 2 * a + 4 * b + 5 == 0}
    return out.pop() if len(out) == 1 else None

