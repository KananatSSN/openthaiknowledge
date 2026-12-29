"""ข้อ 34 — a standard score of 0 makes the mean 40, and 25 points are 2.5 deviations, so s/mean = 10/40.

``check`` tries s in halves."""
PARAMS = {'x': 65, 'z': 2.5, 'mean': 40}
ANSWER = 0.25
VARIANTS = [{'z': 2}, {'x': 60}]


def solve(x=65, z=2.5, mean=40):
    return (x - mean) / z / mean


def check(x=65, z=2.5, mean=40):
    return next(s / 2 / mean for s in range(1, 400) if (x - mean) / (s / 2) == z)
