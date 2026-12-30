"""ข้อ 14 — 52.5/21 = 2.5 m, 2.5 · 10.8 = 27.

``check`` tries the lengths in cm; n is the 21."""
PARAMS = {'n': 21}
ANSWER = 27
TOL = 1e-09
VARIANTS = [{'n': 25}]


def solve(n=21):
    return round(52.5 / n * 10.8, 9)


def check(n=21):
    cm = next(k for k in range(1, 5316) if n * k + 65 == 5315)
    return cm * 1080 / 10000

