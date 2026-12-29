"""ข้อ 35 — all the standard scores add to 0, so Kiti's is −2.5 = (35 − 60)/s and s = 10.

``check`` builds a class of 20 with standard deviation s and adds the other 19 scores."""
from math import sqrt

PARAMS = {'x': 35, 'mean': 60, 'z': 2.5}
ANSWER = 10
VARIANTS = [{'x': 50}, {'z': 1.25}]


def solve(x=35, mean=60, z=2.5):
    return (mean - x) / z


def check(x=35, mean=60, z=2.5):
    found = []
    for tenths in range(1, 1000):
        s = tenths / 10
        d = mean - x                    # 19 others: 17 at one level, two spread to reach s
        level = mean + d / 19
        spare = 20 * s * s - d * d - 19 * (level - mean) ** 2
        if spare < 0:
            continue
        e = sqrt(spare / 2)
        others = [level] * 17 + [level - e, level + e]
        if abs(sum((y - mean) / s for y in others) - z) < 1e-9:
            found.append(s)
    return found[0]
