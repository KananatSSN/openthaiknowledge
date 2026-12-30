"""ข้อ 18 — 16 cars turn off at the second fork and 8 at the third.

``check`` counts the cars that miss zone A; n is the number of cars."""
PARAMS = {'n': 64}
ANSWER = 24
VARIANTS = [{'n': 96}]


def solve(n=64):
    return n // 4 + n // 8


def check(n=64):
    zone_c = n // 2
    zone_b = (n - zone_c) // 2 // 2
    return n - zone_c - zone_b

