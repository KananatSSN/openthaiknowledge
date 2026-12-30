"""ข้อ 18 — 18/20 and 8/10 are different. The answer is the option number.

``check`` tests every statement; o lists the statements."""
from fractions import Fraction

PARAMS = {'o': ('falls', 'upper', 'four', 'ratio', 'range')}
ANSWER = 4
VARIANTS = [{'o': ('ratio', 'falls', 'upper', 'four', 'range')}]


def solve(o=('falls', 'upper', 'four', 'ratio', 'range')):
    assert Fraction(18, 20) != Fraction(8, 10)
    return o.index('ratio') + 1


def check(o=('falls', 'upper', 'four', 'ratio', 'range')):
    a, b = (40, 20, 12, 10), (36, 18, 11, 8)
    change = [x - y for x, y in zip(a, b)]
    true = {'falls': all(x > y for v in (a, b) for x, y in zip(v, v[1:])),
            'upper': change.index(min(change)) == 2 and change.count(min(change)) == 1,
            'four': a[0] == 4 * a[3],
            'ratio': b[1] * a[3] == b[3] * a[1],
            'range': max(b) - min(b) == 28}
    wrong = [k for k, s in enumerate(o, 1) if not true[s]]
    return wrong[0] if len(wrong) == 1 else None

