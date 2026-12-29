"""ข้อ 31 — 88 and 95 lie far above the other weights and pull the mean up, so the median is the fitting average.

The answer is มัธยฐาน when there are values beyond 1.5 quartile ranges, otherwise ค่าเฉลี่ยเลขคณิต.
``check`` sees whether the mean lies above most of the data."""
import statistics

DATA = (41, 88, 46, 42, 43, 49, 44, 45, 43, 95, 47, 48)
PARAMS = {'data': DATA}
ANSWER = 'มัธยฐาน'
VARIANTS = [{'data': (41, 46, 42, 43, 49, 44, 45, 43, 47, 48)}, {'data': (*DATA, 45, 46)}]


def solve(data=DATA):
    q1, _, q3 = statistics.quantiles(data, n=4)
    far = [v for v in data if v < q1 - 1.5 * (q3 - q1) or v > q3 + 1.5 * (q3 - q1)]
    return 'มัธยฐาน' if far else 'ค่าเฉลี่ยเลขคณิต'


def check(data=DATA):
    mean = sum(data) / len(data)
    side = max(sum(v < mean for v in data), sum(v > mean for v in data))
    return 'มัธยฐาน' if side >= 0.75 * len(data) else 'ค่าเฉลี่ยเลขคณิต'
