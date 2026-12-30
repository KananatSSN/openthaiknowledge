"""ข้อ 19 — The three marks add to 215, 5 above 3 · 70; the median is 73 or 74.

``check`` tests all marks; m is the mean 77."""
from itertools import combinations_with_replacement
from statistics import median

PARAMS = {'m': 77}
ANSWER = 2
VARIANTS = [{'m': 78}]


def solve(m=77):
    s = 19 * m - 1248 - 210
    old = [66, 68, 69, 70, 70, 72, 73, 74, 74, 80, 82, 85, 86, 91, 92, 96]
    return len({sorted(old + [70 + i, 70 + j, 70 + s - i - j])[9] for i in range(s + 1) for j in range(s + 1 - i) if max(i, j, s - i - j) <= 30})


def check(m=77):
    old = (66, 68, 69, 70, 70, 72, 73, 74, 74, 80, 82, 85, 86, 91, 92, 96)
    return len({median(old + t) for t in combinations_with_replacement(range(70, 101), 3) if sum(old) + sum(t) == 19 * m})

