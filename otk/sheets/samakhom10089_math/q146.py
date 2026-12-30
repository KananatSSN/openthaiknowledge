"""ข้อ 146 — Adding b changes no deviation and a multiplies each of them: the variance is a²S².

``check`` tests the options on data; the variant multiplies the data only by the size of a, without b."""
from statistics import pvariance

PARAMS = {'shift': True}
ANSWER = 'a²S²'
VARIANTS = [{'shift': False}]


def solve(shift=True):
    # with b = 0 options 2, 3 and 4 are the same number
    return 'a²S²' if shift else 'a²S², a²S² + b, a²S² + b²'


def check(shift=True):
    options = {'aS² + b': lambda a, b, v: a * v + b, 'a²S²': lambda a, b, v: a * a * v,
               'a²S² + b': lambda a, b, v: a * a * v + b, 'a²S² + b²': lambda a, b, v: a * a * v + b * b}
    good = set(options)
    for data in ([1, 4, 4, 9], [2, 3, 11]):
        for a, b in ((2, 3), (-3, 5), (4, -1)):
            b = b if shift else 0
            value = pvariance([a * x + b for x in data])
            good = {k for k in good if abs(options[k](a, b, pvariance(data)) - value) < 1e-9}
    return ', '.join(k for k in options if k in good)
