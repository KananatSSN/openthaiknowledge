"""ข้อ 30 — The mode is the value that occurs most often, so it is one of the data; the range, the mean and the median need not be.

``odd`` keeps to data with an odd number of values, where the median is a middle value too. The answer names the statistics.
``check`` tries many small data sets."""
import statistics
from itertools import combinations_with_replacement

PARAMS = {'odd': False}
ANSWER = 'ฐานนิยม'
VARIANTS = [{'odd': True}]


def solve(odd=False):
    return 'มัธยฐาน, ฐานนิยม' if odd else 'ฐานนิยม'


def check(odd=False):
    kinds = {'พิสัย': lambda d: max(d) - min(d), 'ค่าเฉลี่ยเลขคณิต': statistics.mean, 'มัธยฐาน': statistics.median,
             'ฐานนิยม': statistics.mode}
    sizes = (3, 5) if odd else (3, 4)
    data = [d for n in sizes for d in combinations_with_replacement(range(1, 8), n) if len(statistics.multimode(d)) == 1]
    return ', '.join(name for name, f in kinds.items() if all(f(d) in d for d in data))
