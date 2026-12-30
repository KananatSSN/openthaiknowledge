"""ข้อ 11 — 3,005,000,000; the last one is 305,000,000. The answer is the option number.

``check`` tries every number as the described one; o lists the options."""
from math import prod

PARAMS = {'o': ['1000*3000000+10000*500', '5000000+100*30000000', 'ten digits', 'eight zeros', '10*500000+10000*30000']}
ANSWER = 5
VARIANTS = [{'o': ['5000000+100*30000000', 'ten digits', 'eight zeros', '10*500000+10000*30000', '1000*3000000+10000*500']}]


def solve(o=['1000*3000000+10000*500', '5000000+100*30000000', 'ten digits', 'eight zeros', '10*500000+10000*30000']):
    def value(t):
        return sum(prod(int(x) for x in part.split('*')) for part in t.split('+'))


    sums = [value(t) for t in o if t[0].isdigit()]
    n = max(sums, key=sums.count)
    assert len(str(n)) == 10 and str(n).count('0') == 8
    return next(k for k, t in enumerate(o, 1) if t[0].isdigit() and value(t) != n)


def check(o=['1000*3000000+10000*500', '5000000+100*30000000', 'ten digits', 'eight zeros', '10*500000+10000*30000']):
    # try both numbers that the options give
    checks = {'ten digits': lambda n: 10 ** 9 <= n < 10 ** 10, 'eight zeros': lambda n: str(n).count('0') == 8, '1000*3000000+10000*500': lambda n: n == 3 * 10 ** 9 + 5 * 10 ** 6, '5000000+100*30000000': lambda n: n == 5 * 10 ** 6 + 3 * 10 ** 9, '10*500000+10000*30000': lambda n: n == 5 * 10 ** 6 + 3 * 10 ** 8}
    for n in (3 * 10 ** 9 + 5 * 10 ** 6, 5 * 10 ** 6 + 3 * 10 ** 8):
        wrong = [k for k, t in enumerate(o, 1) if not checks[t](n)]
        if len(wrong) == 1:
            return wrong[0]
    return None

