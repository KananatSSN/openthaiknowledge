"""ข้อ 18 — 6 mangosteens and 13 pears are put together. The answer is the option number.

``check`` computes each story; o holds what is done with the 6 and the 13."""
PARAMS = {'o': ('take', 'join', 'compare', 'fill', 'take')}
ANSWER = 2
VARIANTS = [{'o': ('take', 'compare', 'fill', 'join', 'take')}]


def solve(o=('take', 'join', 'compare', 'fill', 'take')):
    return o.index('join') + 1


def check(o=('take', 'join', 'compare', 'fill', 'take')):
    result = {'take': 13 - 6, 'join': 13 + 6, 'compare': abs(6 - 13), 'fill': next(v for v in range(20) if 6 + v == 13)}
    return next(k for k, w in enumerate(o, 1) if result[w] == 6 + 13)

