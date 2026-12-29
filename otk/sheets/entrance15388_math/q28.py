"""ข้อ 28 — both means are 3; the medians are 3 and 2.5.

``check`` uses the statistics module."""
from statistics import mean, median

PARAMS = {'b': (1, 2, 4, 1, 2, 5, 2, 5, 1, 5, 5, 3)}
ANSWER = '2'
VARIANTS = [{'b': (1, 3, 5)}, {'b': (3, 3, 9)}]
_A = (1, 3, 2, 2, 5, 3, 4, 4, 3)


def solve(b=(1, 2, 4, 1, 2, 5, 2, 5, 1, 5, 5, 3)):
    s, n = sorted(b), len(b)
    same_mean, same_median = sum(b) == 3 * n, (s[n // 2] + s[(n - 1) // 2]) / 2 == 3
    return {(True, True): '1', (True, False): '2', (False, True): '3', (False, False): '4'}[same_mean, same_median]


def check(b=(1, 2, 4, 1, 2, 5, 2, 5, 1, 5, 5, 3)):
    m, d = mean(_A) == mean(b), median(_A) == median(b)
    return '1' if m and d else '2' if m else '3' if d else '4'
