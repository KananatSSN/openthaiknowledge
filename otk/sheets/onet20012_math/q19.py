"""ข้อ 19 — The mean is 275/11 = 25, the 6th mark is 30 and 30 comes most often: mean < median = mode.

``check`` uses the statistics module."""
import statistics
from fractions import Fraction

PARAMS = {'marks': (10, 15, 15, 20, 25, 30, 30, 30, 30, 35, 35)}
ANSWER = 'ค่าเฉลี่ยเลขคณิต < มัธยฐาน = ฐานนิยม'
VARIANTS = [{'marks': (10, 15, 15, 20, 25, 25, 30, 35, 35, 35, 35)}, {'marks': (5, 10, 10, 10, 10, 10, 15, 20, 30, 35, 40)},
            {'marks': (10, 15, 20, 20, 25, 25, 25, 30, 30, 35, 40)}]
NAMES = ('ค่าเฉลี่ยเลขคณิต', 'มัธยฐาน', 'ฐานนิยม')


def order(values):
    ranked = sorted(zip(values, range(3)))
    out = NAMES[ranked[0][1]]
    for (a, _), (b, i) in zip(ranked, ranked[1:]):
        out += (' = ' if a == b else ' < ') + NAMES[i]
    return out


def solve(marks=(10, 15, 15, 20, 25, 30, 30, 30, 30, 35, 35)):
    s = sorted(marks)
    return order((Fraction(sum(s), len(s)), s[len(s) // 2], max(s, key=s.count)))


def check(marks=(10, 15, 15, 20, 25, 30, 30, 30, 30, 35, 35)):
    mode, = statistics.multimode(marks)
    return order((statistics.mean([Fraction(m) for m in marks]), statistics.median(marks), mode))
