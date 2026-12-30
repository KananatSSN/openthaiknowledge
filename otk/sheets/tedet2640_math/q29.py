"""ข้อ 29 — 24, 18, 15, 12, 11.

``check`` throws the dice in all ways; k is the fifth place."""
PARAMS = {'k': 5}
ANSWER = 11
VARIANTS = [{'k': 3}]


def solve(k=5):
    values = {a + b if b - a <= 1 else a * b for a in range(1, 7) for b in range(a, 7)}
    return sorted(values)[-k]


def check(k=5):
    def possible(v):
        return any((abs(a - b) < 2 and a + b == v) or (abs(a - b) > 1 and a * b == v) for a in range(1, 7) for b in range(1, 7))
    place = 0
    for v in range(36, 0, -1):
        place += possible(v)
        if place == k:
            return v
    return None

