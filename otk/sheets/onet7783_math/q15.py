"""ข้อ 15 — A new value at the mean leaves the mean at 3 and adds nothing to the squares, so the variance falls.

``new`` is the added value. The answer is (change of the mean, change of the variance).
``check`` uses the statistics module, for sample and population variance."""
import statistics
from fractions import Fraction

DATA = (1, 2, 2, 3, 3, 3, 4, 4, 5)
PARAMS = {'new': 3}
ANSWER = ('ไม่เปลี่ยนแปลง', 'ลดลง')
VARIANTS = [{'new': 9}, {'new': -4}]


def word(before, after):
    return 'ไม่เปลี่ยนแปลง' if before == after else 'เพิ่มขึ้น' if after > before else 'ลดลง'


def solve(new=3):
    n, mean = len(DATA), Fraction(sum(DATA), len(DATA))
    squares = sum((x - mean) ** 2 for x in DATA)
    after = squares + (new - mean) ** 2 * Fraction(n, n + 1)
    return word(mean, (sum(DATA) + new) / Fraction(n + 1)), word(squares / (n - 1), after / n)


def check(new=3):
    a, b = [Fraction(x) for x in DATA], [Fraction(x) for x in (*DATA, new)]
    sample = word(statistics.variance(a), statistics.variance(b))
    assert sample == word(statistics.pvariance(a), statistics.pvariance(b))
    return word(statistics.mean(a), statistics.mean(b)), sample
