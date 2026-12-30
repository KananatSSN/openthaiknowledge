"""ข้อ 14 — 3150 ml.

``check`` pours vase after vase; c is the last vase in ml."""
PARAMS = {'c': 2000}
ANSWER = 153
VARIANTS = [{'c': 2200}]


def solve(c=2000):
    half = (1500 + 1000 + 1800 + c) // 2
    return half // 1000 + half % 1000


def check(c=2000):
    litres = rest = 0
    for v in (1500, 1000, 1800, c):
        rest += v // 2
        while rest >= 1000:
            litres, rest = litres + 1, rest - 1000
    return litres + rest

