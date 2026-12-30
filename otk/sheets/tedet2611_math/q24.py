"""ข้อ 24 — A ball lifts the water by 2 and a triangle by 1, so 1 and 2 marks are left.

``check`` tries what the things do; b is the 5 marks of jar B."""
PARAMS = {'b': 5}
ANSWER = 3
VARIANTS = [{'b': 6}]


def solve(b=5):
    ball = 3 - 1
    triangle = 4 - 3
    return (5 - 2 * ball) + (b - 3 * triangle)


def check(b=5):
    found = {x + y for ball in range(5) for tri in range(5) for x in range(6) for y in range(7) if 1 + ball == 3 and 1 + ball + tri == 4 and x + ball + ball == 5 and y + tri + tri + tri == b}
    return found.pop() if len(found) == 1 else None

