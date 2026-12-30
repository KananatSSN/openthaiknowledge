"""ข้อ 2 — x^(log_b y) = y^(log_b x), so it is 2566^(log₅₄₃ 2023).

``check`` compares the logarithms of the options; b is the base 543."""
from math import log

PARAMS = {'x': 2023, 'b': 543}
ANSWER = '2566^log_543(2023)'
VARIANTS = [{'x': 543, 'b': 2023}]


def solve(x=2023, b=543):
    return f'2566^log_{b}({x})'


def check(x=2023, b=543):
    target = log(2566) / log(b) * log(x)
    good = []
    for p in (2023, 2566, 543):
        for q in (2023, 2566, 543):
            for r in (2023, 2566, 543):
                if len({p, q, r}) == 3 and (p, r, q) != (x, 2566, b) and abs(log(r) / log(q) * log(p) - target) < 1e-9:
                    good.append(f'{p}^log_{q}({r})')
    return ', '.join(good)
