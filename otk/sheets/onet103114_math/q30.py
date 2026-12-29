"""ข้อ 30 — The mean is 86/20 = 4.3, the median 4 and the mode 3: mean > median > mode, skewed to the right.

The answer is (mean, median, mode, shape). ``check`` lists the 20 customers."""
import statistics
from fractions import Fraction

PARAMS = {'times': (3, 4, 5, 6, 7, 8), 'people': (8, 5, 3, 2, 1, 1)}
ANSWER = (4.3, 4, 3, 'เบ้ขวา')
VARIANTS = [{'people': (1, 1, 2, 3, 5, 8)}, {'people': (9, 3, 3, 2, 2, 1)}, {'people': (1, 3, 5, 5, 3, 1)}]


def shape(mean, median, mode):
    if mean > median > mode:
        return 'เบ้ขวา'
    return 'เบ้ซ้าย' if mean < median < mode else 'อื่น ๆ'


def solve(times=(3, 4, 5, 6, 7, 8), people=(8, 5, 3, 2, 1, 1)):
    n = sum(people)
    mean = Fraction(sum(t * p for t, p in zip(times, people)), n)

    def at(k):
        for t, p in zip(times, people):
            if k <= p:
                return t
            k -= p
    median = Fraction(at((n + 1) // 2) + at(n // 2 + 1), 2)
    mode = times[people.index(max(people))]
    return (mean, median, mode, shape(mean, median, mode))


def check(times=(3, 4, 5, 6, 7, 8), people=(8, 5, 3, 2, 1, 1)):
    data = [t for t, p in zip(times, people) for _ in range(p)]
    out = (statistics.fmean(data), statistics.median(data), statistics.mode(data))
    return (*out, shape(*out))
