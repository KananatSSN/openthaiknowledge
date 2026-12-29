"""ข้อ 24 — The mean and the median are both 125, so adding 125 leaves them, the range and the mode; only the deviation changes.

``new`` is the added value. The answer lists the measures that change. ``check`` works from the definitions."""
import statistics
from fractions import Fraction

DATA = (90, 110, 120, 120, 120, 130, 130, 140, 140, 150)
PARAMS = {'new': 125}
ANSWER = 'ส่วนเบี่ยงเบนมาตรฐาน'
VARIANTS = [{'new': 130}, {'new': 160}, {'new': 120}]
NAMES = ('พิสัย', 'ฐานนิยม', 'มัธยฐาน', 'ค่าเฉลี่ยเลขคณิต', 'ส่วนเบี่ยงเบนมาตรฐาน')


def solve(new=125):
    def measures(d):
        return (max(d) - min(d), statistics.multimode(d), statistics.median(d), statistics.mean([Fraction(x) for x in d]),
                statistics.variance([Fraction(x) for x in d]))
    pairs = zip(NAMES, measures(DATA), measures(sorted((*DATA, new))))
    return ', '.join(k for k, a, b in pairs if a != b)


def check(new=125):
    d = sorted((*DATA, new))
    old_mean, squares = Fraction(sum(DATA), 10), sum((x - Fraction(sum(DATA), 10)) ** 2 for x in DATA)
    mean = Fraction(sum(d), 11)
    top = max(d.count(x) for x in d)
    out = (not DATA[0] <= new <= DATA[-1], {x for x in d if d.count(x) == top} != {120}, d[5] != 125, mean != old_mean,
           sum((x - mean) ** 2 for x in d) * 9 != squares * 10)
    return ', '.join(k for k, t in zip(NAMES, out) if t)
