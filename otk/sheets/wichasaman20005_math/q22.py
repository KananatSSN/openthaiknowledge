"""ข้อ 22 — the others sort to 3.5, 5, 7, 8, 8.5, 12 (sum 44). If x ≤ 7 the median is 7 and x = 5 (a repeat: a mode);
if x ≥ 8 the median is 8 and x = 12 (a repeat); so 7 ≤ x ≤ 8 with 44 + x = 7x, x = 22/3. R = 12 − 3.5 = 17/2, and
R − x = 7/6.

``others`` are the six known values (distinct). ``check`` scans x on a fine rational grid (mean − median is piecewise
linear between grid points), keeps the exact zeros where no value repeats, and reads off R − x."""
from fractions import Fraction as F

PARAMS = {'others': (F(7, 2), 12, 7, F(17, 2), 8, 5)}
ANSWER = F(7, 6)
VARIANTS = [{'others': (1, 6, F(19, 2), 11, F(27, 2), 14)}, {'others': (1, 4, 7, F(15, 2), F(23, 2), F(29, 2))},
            {'others': (4, F(11, 2), F(17, 2), 9, 10, 14)}]


def solve(others=(F(7, 2), 12, 7, F(17, 2), 8, 5)):
    s = sorted(F(v) for v in others)
    S = sum(s)
    found = set()
    for x in (7 * s[2] - S, S / 6, 7 * s[3] - S):
        if x in s:
            continue
        data = sorted(s + [x])
        if sum(data) / 7 == data[3]:
            found.add(x)
    if len(found) != 1:
        return None
    x = found.pop()
    return max(s + [x]) - min(s + [x]) - x


def check(others=(F(7, 2), 12, 7, F(17, 2), 8, 5)):
    s = [F(v) for v in others]
    h = lambda x: sum(s + [x]) / 7 - sorted(s + [x])[3]
    lo, hi = min(s) - 60, max(s) + 60
    step = F(1, 60)
    xs = []
    x = lo
    prev = h(x)
    while x < hi:
        nx = x + step
        cur = h(nx)
        if cur == 0:
            xs.append(nx)
        elif prev * cur < 0:
            r = x + step * prev / (prev - cur)
            if h(r) == 0:
                xs.append(r)
        x, prev = nx, cur
    xs = [x for x in set(xs) if x not in s]
    if len(xs) != 1:
        return None
    x = xs[0]
    return max(s + [x]) - min(s + [x]) - x
