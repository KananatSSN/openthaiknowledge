"""ข้อ 30 — f = 1 − 1/(c + ½) with c = cos(2x° + 10°) is at most 1/3 or at least 3; it is 3 at c = −1, α = 85: tan 2100° = −√3.

``a`` and ``b`` are the 35 and 25 (their sum stays 60) and ``n`` the 2015. ``check`` scans x in hundredths."""
import math

PARAMS = {'a': 35, 'b': 25, 'n': 2015}
ANSWER = -math.sqrt(3)
VARIANTS = [{'a': 40, 'b': 20}, {'a': 50, 'b': 10}, {'n': 100}]


def solve(a, b, n):
    return math.tan(math.radians(n + (180 - a + b) / 2))


def check(a, b, n):
    t = lambda d: math.tan(math.radians(d))
    best = None
    for k in range(1, 9000):
        x = k / 100
        if min(abs((a + x) % 180 - 90), abs((b - x) % 180 - 90)) < 1e-9:
            continue
        v = t(a + x) * t(b - x)
        if round(v) >= 1 and abs(v - round(v)) < 1e-9 and (best is None or round(v) < best[0]):
            best = round(v), x
    return t(n + best[1])
