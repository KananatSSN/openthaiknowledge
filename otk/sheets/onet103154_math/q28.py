"""ข้อ 28 — 158 lies inside the data, so the range stays 11; the mean and the median fall and 158 becomes the only mode.

The answer names the statistics that do not change. ``check`` uses the statistics module on both lists."""
import statistics

DATA = (155, 157, 158, 158, 160, 161, 161, 163, 165, 166)
PARAMS = {'data': DATA, 'extra': 158}
ANSWER = 'พิสัย'
VARIANTS = [{'extra': 170}, {'data': (155, 158, 158, 158, 161), 'extra': 158}]


def solve(data=DATA, extra=158):
    def stats(xs):
        s, n = sorted(xs), len(xs)
        top = max(s.count(v) for v in s)
        return (sum(s) * 27720 // n, s[(n - 1) // 2] + s[n // 2], {v for v in s if s.count(v) == top}, s[-1] - s[0])
    names = ('ค่าเฉลี่ยเลขคณิต', 'มัธยฐาน', 'ฐานนิยม', 'พิสัย')
    return ', '.join(m for m, a, b in zip(names, stats(data), stats((*data, extra))) if a == b) or 'ไม่มี'


def check(data=DATA, extra=158):
    more = [*data, extra]
    out = ['ค่าเฉลี่ยเลขคณิต'] if extra == statistics.mean(data) else []
    if statistics.median(data) == statistics.median(more):
        out.append('มัธยฐาน')
    if sorted(statistics.multimode(data)) == sorted(statistics.multimode(more)):
        out.append('ฐานนิยม')
    if min(data) <= extra <= max(data):
        out.append('พิสัย')
    return ', '.join(out) or 'ไม่มี'
