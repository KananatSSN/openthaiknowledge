"""ข้อ 29 — x + y + z = 60, so z = 30, x = 20, y = 10 and the squares add up to 1400.

``check`` searches x; sums are the three sums."""
PARAMS = {'sums': (30, 40, 50)}
ANSWER = 1400
VARIANTS = [{'sums': (10, 12, 14)}]


def solve(sums=(30, 40, 50)):
    half = sum(sums) / 2
    return sum((half - s) ** 2 for s in sums)


def check(sums=(30, 40, 50)):
    for x in range(-100, 101):
        y = sums[0] - x
        z = sums[1] - y
        if x + z == sums[2]:
            return x * x + y * y + z * z

