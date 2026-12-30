"""ข้อ 13 — The neon lamp has 195 − 185 = 10 g.

``check`` evens the values out; m is the mean 39."""
PARAMS = {'m': 39}
ANSWER = 64
VARIANTS = [{'m': 41}]


def solve(m=39):
    v = [25, 23, 63, 74]
    v.append(5 * m - sum(v))
    return max(v) - min(v)


def check(m=39):
    for neon in range(1000):
        v = (10 * 2 + 5, neon, 10 * 2 + 3, 10 * 6 + 3, 10 * 7 + 4)
        if sum(x - m for x in v) == 0:
            return max(v) - min(v)
    return None

