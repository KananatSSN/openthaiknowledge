"""ข้อ 34 — (1) it is (a − 1)a(a + 1)(a + 2); (2) −1 gives 0 and −2 already gives −5.

``check`` tests many whole numbers."""
PARAMS = {'d': 3, 'n': 1}                       # the divisor, the number of members
ANSWER = '(1), (2)'
VARIANTS = [{'d': 5}, {'n': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(d=3, n=1):
    return _label(24 % d == 0, n == 1)


def check(d=3, n=1):
    return _label(all((a ** 4 + 2 * a ** 3 - a * a - 2 * a) % d == 0 for a in range(-60, 61)),
                  sum(6 * x ** 3 + 17 * x * x + 14 * x + 3 >= 0 for x in range(-200, 0)) == n)
