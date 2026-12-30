"""ข้อ 15 — 10 % are 40 people, so 56 % are 224.

``check`` finds the whole first; d is the 40."""
PARAMS = {'d': 40}
ANSWER = 224
VARIANTS = [{'d': 50}]


def solve(d=40):
    return d * 56 // 10


def check(d=40):
    whole = next(k for k in range(100, 5001, 50) if k * 12 // 100 - k * 2 // 100 == d)
    return whole * 56 // 100
