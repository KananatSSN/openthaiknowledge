"""ข้อ 27 — Mode 4 < median 4.5 < mean 5: option 2.

The answer names the three averages from least to greatest. ``check`` uses the statistics module."""
import statistics
from collections import Counter

DATA = (4, 9, 2, 7, 6, 5, 4, 6, 3, 4)
PARAMS = {'data': DATA}
ANSWER = 'ฐานนิยม < มัธยฐาน < ค่าเฉลี่ยเลขคณิต'
VARIANTS = [{'data': (1, 7, 7, 7, 6, 2)}, {'data': (4, 4, 4, 5, 6, 7, 30)}]


def solve(data=DATA):
    s, n = sorted(data), len(data)
    values = {'ฐานนิยม': Counter(s).most_common(1)[0][0], 'มัธยฐาน': (s[(n - 1) // 2] + s[n // 2]) / 2,
              'ค่าเฉลี่ยเลขคณิต': sum(s) / n}
    return ' < '.join(sorted(values, key=values.get))


def check(data=DATA):
    pairs = [(statistics.mean(data), 'ค่าเฉลี่ยเลขคณิต'), (statistics.median(data), 'มัธยฐาน'), (statistics.mode(data), 'ฐานนิยม')]
    return ' < '.join(name for _, name in sorted(pairs))
