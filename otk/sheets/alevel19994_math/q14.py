"""ข้อ 14 — The mean 55.2 is below the median 56, which is below the mode 60: skewed to the left.

This is the school rule; the third-moment skewness of these data is slightly positive.
``check`` compares with the statistics module."""
import statistics

PARAMS = {'data': (35, 40, 40, 45, 52, 60, 60, 60, 75, 85)}
ANSWER = 'เบ้ซ้าย'
VARIANTS = [{'data': (40, 40, 40, 45, 52, 60, 60, 75, 85, 90)}, {'data': (30, 40, 50, 50, 50, 60, 70)},
            {'data': (10, 35, 48, 52, 60, 60, 65)}]


def solve(data=(35, 40, 40, 45, 52, 60, 60, 60, 75, 85)):
    s, n = sorted(data), len(data)
    mean, median = sum(s) / n, (s[(n - 1) // 2] + s[n // 2]) / 2
    mode = max(s, key=s.count)
    if mean < median < mode:
        return 'เบ้ซ้าย'
    if mode < median < mean:
        return 'เบ้ขวา'
    return 'สมมาตร' if mean == median == mode else 'อื่น ๆ'


def check(data=(35, 40, 40, 45, 52, 60, 60, 60, 75, 85)):
    mode, = statistics.multimode(data)
    low, high = statistics.fmean(data) - statistics.median(data), mode - statistics.median(data)
    return {(True, True): 'เบ้ซ้าย', (False, False): 'เบ้ขวา'}[low < 0, high > 0] if low * high < 0 else (
        'สมมาตร' if low == high == 0 else 'อื่น ๆ')
