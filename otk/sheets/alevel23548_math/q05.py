"""ข้อ 5 — A swims for 30 min; 40/v + 20/v = 96 gives v = 0.625 and 64 min on the bicycle; B takes 50 min: 14.

``check`` bisects for the speed."""
PARAMS = {'total': 126}
ANSWER = 14
VARIANTS = [{'total': 150}]


def solve(total=126):
    return (total - 1.5 / 0.05) * 40 / 60 - 40 / 0.8


def check(total=126):
    lo, hi = 0.01, 10.0
    for _ in range(100):
        v = (lo + hi) / 2
        lo, hi = (v, hi) if 1.5 / 0.05 + 40 / v + 10 / (v / 2) > total else (lo, v)
    return 40 / lo - 40 / 0.8
