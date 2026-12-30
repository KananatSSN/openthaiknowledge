"""ข้อ 19 — ab + ac = 45.

``check`` tries whole a, b and c; p is the product −10."""
PARAMS = {'p': -10}
ANSWER = 55
VARIANTS = [{'p': 10}]


def solve(p=-10):
    return 45 - p


def check(p=-10):
    out = {a * c for a in (1, 5, -1, -5) for b in range(-50, 51) for c in range(-120, 121) if a * b == p and a * (b + c) == 45}
    return out.pop() if len(out) == 1 else None

