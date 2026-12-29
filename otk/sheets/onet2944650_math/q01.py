"""ข้อ 1 — The values are −2, 2, −1, 1 and −1.

``check`` writes each absolute value as the larger of ±t."""
PARAMS = {'k': 4}                               # −|2 − k| in option 1
ANSWER = 1
VARIANTS = [{'k': 2}]                           # 0: then options 3 and 5 share the least value


def solve(k=4):
    v = [-abs(2 - k), 2, -1, 1, -1]
    return v.index(min(v)) + 1


def check(k=4):
    def size(t):
        return max(t, -t)
    v = (-size(2 - k), -size(2) + size(-4), -size(-5 + 6), size(-6) - size(5), -size(-6 + 5))
    return next(i for i, x in enumerate(v, 1) if all(x <= y for y in v))
