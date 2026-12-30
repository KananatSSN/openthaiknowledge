"""ข้อ 28 — Bangkok, 37 − 27.

``check`` lets the differences grow; h is the 37 of Bangkok."""
PARAMS = {'h': 37}
ANSWER = 10
VARIANTS = [{'h': 36}]


def solve(h=37):
    low, high = (20, 22, 28, 25, 29, 27), (27, 30, 32, 33, 33, h)
    return max(b - a for a, b in zip(low, high))


def check(h=37):
    towns = ((20, 27), (22, 30), (28, 32), (25, 33), (29, 33), (27, h))
    d = 0
    while any(a + d < b for a, b in towns):
        d += 1
    return d

