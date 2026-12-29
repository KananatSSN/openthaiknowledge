"""ข้อ 6 — |a| > 0 and b² > 0, so bc > 0; the sign of a stays free, so ac > 0 need not hold.

``bars`` names the letter inside the absolute value bars, '' for none. The answer lists the statements that always hold.
``check`` tries signs."""
from itertools import product

PARAMS = {'bars': 'a'}
ANSWER = 'ข'
VARIANTS = [{'bars': 'b'}, {'bars': ''}]


def solve(bars='a'):
    # the factor inside the bars loses its sign; the product of the other two is then positive
    return {'a': 'ข', 'b': 'ก', '': 'ไม่มี'}[bars]


def check(bars='a'):
    fits = []
    for a, b, c in product((-2, -1, 0, 1, 2), repeat=3):
        value = (abs(a) if bars == 'a' else a) * (abs(b) if bars == 'b' else b) ** 3 * c
        if value > 0:
            fits.append((a, b, c))
    true = ['ก'] if all(a * c > 0 for a, _, c in fits) else []
    if all(b * c > 0 for _, b, c in fits):
        true.append('ข')
    return ', '.join(true) or 'ไม่มี'
