"""ข้อ 13 — 14% of a is 56, so a = 400 and a²/(4a) = a/4 = 100 (option 1).

The answer is a²/(4a). ``check`` searches a.
"""

PARAMS = {"pct": 14, "part": 56}
ANSWER = 100.0
VARIANTS = [{"part": 70}, {"pct": 25, "part": 50}, {"pct": 8, "part": 32}]
TOL = 1e-9


def solve(pct=14, part=56):
    return part * 100 / pct / 4


def check(pct=14, part=56):
    a = next(a for a in range(1, 10 ** 6) if a * pct == part * 100)
    return a * a / (4 * a)
