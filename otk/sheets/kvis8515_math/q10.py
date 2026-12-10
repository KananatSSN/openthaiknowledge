"""ข้อ II.2 — at h:m (h = 9), the minute hand 3 minutes later (6(m + 3)°) is opposite the hour hand 12 minutes earlier (30h + (m − 12)/2 °):
5.5m = 156 + 30h + 360j, so m = 12 for h = 9: 09:12.

The answer is (h, m). ``solve`` solves the linear equation; ``check`` scans the hour for a sign change of the wrapped angle and bisects.
"""

PARAMS = {"h": 9, "ahead": 3, "back": 12}
ANSWER = (9, 12.0)
VARIANTS = [{"h": 10}, {"h": 3}, {"ahead": 5, "back": 5}]
TOL = 1e-6


def solve(h=9, ahead=3, back=12):
    base = 180 - 6 * ahead + 30 * h - back / 2
    for j in range(-3, 4):
        m = (base + 360 * j) / 5.5
        if 0 <= m < 60:
            return (h, round(m, 6))
    return None


def check(h=9, ahead=3, back=12):
    def gap(m):
        d = (6 * (m + ahead) - (30 * h + (m - back) / 2) - 180) % 360
        return d - 360 if d > 180 else d

    xs = [i / 100 for i in range(6000)]
    for a, b in zip(xs, xs[1:]):
        if gap(a) == 0:
            return (h, round(a, 6))
        if gap(a) < 0 < gap(b):
            for _ in range(100):
                mid = (a + b) / 2
                a, b = (mid, b) if gap(mid) < 0 else (a, mid)
            return (h, round((a + b) / 2, 6))
    return None
