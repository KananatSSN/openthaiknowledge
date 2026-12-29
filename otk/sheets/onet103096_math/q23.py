"""ข้อ 23 — The median is 170 and the 13th value moves it to 160–180 at most, so it cannot rise by 20.

``rise`` is the rise in option 3. The answer lists the impossible options. ``check`` tries every new value."""
import statistics

DATA = (110, 118, 130, 150, 150, 160, 180, 190, 210, 220, 230, 240)
PARAMS = {'rise': 20}
ANSWER = '3'
VARIANTS = [{'rise': 11}, {'rise': 10}, {'rise': 1}]


def solve(rise=20):
    # the new median lies between the 6th and 7th values
    return '3' if (DATA[5] + DATA[6]) / 2 + rise > DATA[6] else 'ไม่มี'


def check(rise=20):
    seen = set()
    mean, median, spread = sum(DATA) / 12, statistics.median(DATA), DATA[-1] - DATA[0]
    for x in {*range(0, 500), mean}:
        d = (*DATA, x)
        seen |= {k for k, t in ((1, abs(sum(d) / 13 - mean) < 1e-9), (2, statistics.median(d) == median),
                                (3, statistics.median(d) == median + rise), (4, max(d) - min(d) == spread),
                                (5, max(d) - min(d) == spread + 20)) if t}
    return ', '.join(str(k) for k in range(1, 6) if k not in seen) or 'ไม่มี'
