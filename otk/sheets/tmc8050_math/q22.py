"""ข้อ 22 — The marks have mean 35, median 30, mode 25 and standard deviation 10: (1) and (2) hold.

``check`` builds ten numbers with the given measures and computes the marks from them. The numbers are not all whole: with
whole numbers of right answers and a single mode the variance would be at least 4.4, so the printed data cannot occur
exactly; the statements depend only on the measures. sd is the given standard deviation."""
from statistics import mean, median, multimode, pstdev

PARAMS = {'sd': 2}
ANSWER = '1, 2'
VARIANTS = [{'sd': 3}]


def solve(sd=2):
    return '1, 2' + (', 3' if 5 * sd == 15 else '')


def check(sd=2):
    low = [3, 3, 3, 3.9, 4, 4]
    m = (50 - sum(low)) / 4
    s = ((10 * (sd * sd + 25) - sum(v * v for v in low) - 4 * m * m) / 6) ** 0.5
    x = low + [m - s, m - s, m, m + 2 * s]
    assert min(x[6:]) > 4 and abs(mean(x) - 5) < 1e-9 and median(x) == 4 and multimode(x) == [3] and abs(pstdev(x) - sd) < 1e-9
    y = [5 * v + 10 for v in x]
    a, b, c = mean(y), median(y), multimode(y)[0]
    good = (abs(abs(a - b) - abs(b - c)) < 1e-9, abs(a + b + c - 90) < 1e-9, abs(pstdev(y) - 15) < 1e-9)
    return ', '.join(k for k, ok in zip('123', good) if ok)
