"""ข้อ 1 — 7 + 6.

``check`` takes the other numbers from the sum of all; p lists shapes and numbers."""
PARAMS = {'p': (('circle', 7), ('square', 2), ('triangle', 4), ('pentagon', 8), ('circle', 6), ('star', 9))}
ANSWER = 13
VARIANTS = [{'p': (('circle', 7), ('circle', 2), ('triangle', 4), ('pentagon', 8), ('circle', 6), ('star', 9))}]


def solve(p=(('circle', 7), ('square', 2), ('triangle', 4), ('pentagon', 8), ('circle', 6), ('star', 9))):
    return sum(v for w, v in p if w == 'circle')


def check(p=(('circle', 7), ('square', 2), ('triangle', 4), ('pentagon', 8), ('circle', 6), ('star', 9))):
    return sum(v for _, v in p) - sum(v for w, v in p if w in ('square', 'triangle', 'pentagon', 'star'))

