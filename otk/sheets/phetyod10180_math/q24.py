"""ข้อ 24 — The area is 9 + 2 = 11; below y = mx lie 9m/2 + 2 = 11/2, so m = 7/9.

The printed key gives 2/3, which leaves only 5 below the line. ``check`` measures the area below the line and bisects; w is
the length of the foot."""
PARAMS = {'w': 5}
ANSWER = 7 / 9
VARIANTS = [{'w': 4}]
TOL = 1e-3


def solve(w=5):
    foot = w - 3
    return ((9 + foot) / 2 - foot) / 4.5


def check(w=5):
    n = 4000

    def below(m):
        total = 0
        for i in range(n):
            x = w * (i + 0.5) / n
            total += min(m * x, 3 if x < 3 else 1)
        return total * w / n
    lo, hi = 0.0, 3.0
    for _ in range(30):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if below(m) < (9 + w - 3) / 2 else (lo, m)
    return lo
