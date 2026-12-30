"""ข้อ 8 — y = 10x and y = (√3/2)x are linear. The answer is the option number.

``check`` looks at equal steps of the values; o lists the options."""
from math import sqrt

PARAMS = {'o': ('AB', 'AC', 'AD', 'BC', 'BD')}
ANSWER = 4
VARIANTS = [{'o': ('AB', 'BC', 'AD', 'AC', 'BD')}]


def solve(o=('AB', 'AC', 'AD', 'BC', 'BD')):
    power = {'A': 3, 'B': 1, 'C': 1, 'D': -1}
    return o.index(''.join(k for k in 'ABCD' if power[k] == 1)) + 1


def check(o=('AB', 'AC', 'AD', 'BC', 'BD')):
    rule = {'A': lambda x: x ** 3, 'B': lambda x: 10 * x, 'C': lambda x: sqrt(x * x - x * x / 4), 'D': lambda x: 60 / x}
    line = ''.join(k for k, f in rule.items() if all(abs(f(x) - 2 * f(x + 1) + f(x + 2)) < 1e-9 for x in range(1, 6)))
    return o.index(line) + 1

