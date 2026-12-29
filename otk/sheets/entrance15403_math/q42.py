"""ข้อ 42 — The mean is 22/7 = 3.14; the variance is (5(0.16 + 4) + 2(1 + 36))/7 − 3.14² = 3.67, and √3.67 = 1.91.

``check`` builds seven days with these means and deviations."""
from math import sqrt

PARAMS = {'days': (5, 2)}
ANSWER = '3'
VARIANTS = [{'days': (4, 4)}]
_O = ((3.14, 0.40), (3.14, 0.90), (3.14, 1.91), (4.00, 0.90), (4.00, 2.41))


def _pick(m, s):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (round(m, 2), round(s, 2))) or 'ไม่มี'


def solve(days=(5, 2)):
    a, b = days
    m = (2 * a + 6 * b) / (a + b)
    return _pick(m, sqrt((a * (0.16 + 4) + b * (1 + 36)) / (a + b) - m * m))


def check(days=(5, 2)):
    def group(n, m, s):                         # half above and half below; an odd day stays in the middle
        k = n // 2
        d = s * sqrt(n / (2 * k))
        return [m - d] * k + [m + d] * k + [m] * (n % 2)
    x = group(days[0], 2, 0.4) + group(days[1], 6, 1)
    m = sum(x) / len(x)
    return _pick(m, sqrt(sum((v - m) ** 2 for v in x) / len(x)))
