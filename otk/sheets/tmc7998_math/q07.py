"""ข้อ 7 — 80 minutes for 112 km: 112 · 60/80 = 84 km/h.

``check`` counts the way in minutes; end is the time of arrival."""
PARAMS = {'end': (13, 15)}
ANSWER = 84
TOL = 1e-9
VARIANTS = [{'end': (13, 35)}]


def solve(end=(13, 15)):
    return 112 / (end[0] + end[1] / 60 - 11 - 55 / 60)


def check(end=(13, 15)):
    h, m, count = 11, 55, 0
    while (h, m) != tuple(end):
        h, m, count = h + (m + 1) // 60, (m + 1) % 60, count + 1
    return 112 / count * 60

