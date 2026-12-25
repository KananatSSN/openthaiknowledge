"""ข้อ 3 — 725 + 160 − 813 = 72.

``study``, ``work`` and ``either`` are the numbers. ``check`` tries the size of the overlap."""
PARAMS = {'study': 725, 'work': 160, 'either': 813}
ANSWER = 72
VARIANTS = [{'either': 885}, {'study': 700}, {'work': 100}]


def solve(study, work, either):
    return study + work - either


def check(study, work, either):
    return next(b for b in range(min(study, work) + 1) if (study - b) + (work - b) + b == either)
