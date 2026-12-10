"""ข้อ 20 — the elder leaves at 8:00 at 24 km/h, the younger at 8:06 at 30 km/h: the 2.4 km lead closes at 6 km/h in 0.4 h, so the younger rides
12 km.

The answer is the younger's distance. ``check`` steps time in seconds until they meet.
"""

PARAMS = {"v1": 24, "v2": 30, "lag": 6}
ANSWER = 12.0
VARIANTS = [{"lag": 10}, {"v2": 40}, {"v1": 12, "v2": 18, "lag": 15}]
TOL = 1e-6


def solve(v1=24, v2=30, lag=6):
    return v2 * v1 * lag / 60 / (v2 - v1)


def check(v1=24, v2=30, lag=6):
    t = lag * 60
    while v2 * (t - lag * 60) < v1 * t:
        t += 1
    return v2 * (t - lag * 60) / 3600
