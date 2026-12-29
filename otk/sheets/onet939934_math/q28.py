"""ข้อ 28 — Place 33·31/100 = 10.23: 66 + 0.23·(71 − 66) = 67.15.

``check`` finds the point on the line between neighbouring places by bisection."""
PARAMS = {'k': 33}
ANSWER = 67.15
VARIANTS = [{'k': 50}]
DATA = (33, 37, 43, 44, 44, 55, 58, 65, 65, 66, 71, 74, 75, 75, 78, 81, 81, 81, 82, 84, 86, 86, 87, 89, 89, 92, 92, 93, 93, 95)


def solve(k=33):
    whole, part = divmod(k * 31, 100)
    return DATA[whole - 1] + part / 100 * (DATA[whole] - DATA[whole - 1])


def check(k=33):
    def place(v):                               # place of a value, straight between data
        for i in range(29):
            if DATA[i] <= v < DATA[i + 1]:
                return i + 1 + (v - DATA[i]) / (DATA[i + 1] - DATA[i])
        return 30
    lo, hi = 33.0, 95.0
    for _ in range(100):
        v = (lo + hi) / 2
        lo, hi = (v, hi) if place(v) < k * 31 / 100 else (lo, v)
    return lo
