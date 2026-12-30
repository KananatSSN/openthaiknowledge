"""ข้อ 14 — The line rises (4.5 − 1.5)/2 = 1.5 for each metre: 150 + 1.5 = 151.5.

``check`` goes along the line metre by metre; t is the 4.5."""
PARAMS = {'t': 4.5}
ANSWER = 151.5
TOL = 1e-09
VARIANTS = [{'t': 3.5}]


def solve(t=4.5):
    return (t - 1.5) / 2 * 100 + 1.5


def check(t=4.5):
    y = 1.5
    for _ in range(50):
        y += t - 1.5                                           # two metres at a time
    return y

