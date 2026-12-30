"""ข้อ 7 — 21 − 7.

``check`` tries every top face and leaves out both; s is the sum of opposite faces."""
PARAMS = {'s': 7}
ANSWER = 14
VARIANTS = [{'s': 9}]


def solve(s=7):
    return 3 * s - s


def check(s=7):
    pairs = [(a, s - a) for a in range(1, 4)]
    all_faces = sum(a + b for a, b in pairs)
    left = {all_faces - a - b for a, b in pairs}
    return left.pop() if len(left) == 1 else None

