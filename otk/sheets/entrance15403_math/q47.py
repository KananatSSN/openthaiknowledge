"""ข้อ 47 — A higher normal curve is a narrower one. Other shapes also have 68%; s > s² when s < 1; a mean says nothing of each worker; the mean deviation is at most s.

``check`` gives an example against each of the others."""
from math import exp, pi, sqrt

PARAMS = {'word': 'lower'}                      # the spread of the higher curve in statement 5
ANSWER = '5'
VARIANTS = [{'word': 'greater'}]


def solve(word='lower'):
    return '5' if word == 'lower' else 'ไม่มี'


def check(word='lower'):
    def parts(x):
        m = sum(x) / len(x)
        return m, sqrt(sum((v - m) ** 2 for v in x) / len(x)), sum(abs(v - m) for v in x) / len(x)
    x = [-1] * 16 + [0] * 68 + [1] * 16         # 68% inside one deviation, but only three values
    m, s, d = parts(x)
    one = not 0.67 < sum(abs(v - m) <= s for v in x) / 100 < 0.69
    two = s < s * s
    a, b = [1, 9], [4, 4]
    three = not (sum(a) > sum(b)) or min(a) > max(b)
    four = d > s

    def top(t):
        return max(exp(-(k / 10 / t) ** 2 / 2) / (t * sqrt(2 * pi)) for k in range(-50, 51))
    five = all((top(p) > top(q)) == (p < q if word == 'lower' else p > q) for p, q in ((1, 2), (3, 0.5)))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v) or 'ไม่มี'
