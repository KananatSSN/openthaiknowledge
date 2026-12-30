"""ข้อ 17 — 35, 35, 38 and two more values: 200 − 108.

``check`` searches the values; m is the 40."""
from statistics import median, multimode

PARAMS = {'m': 40}
ANSWER = 92
VARIANTS = [{'m': 42}]


def solve(m=40):
    return 5 * m - 108


def check(m=40):
    out = set()
    for x in range(38, 200):
        y = 5 * m - 35 - 35 - 38 - x
        if y >= x:
            d = (35, 35, 38, x, y)
            if median(d) == 38 and multimode(d) == [35]:
                out.add(x + y)
    return out.pop() if len(out) == 1 else None

