"""ข้อ 30 — 6418 became 7093.

``check`` compares all codes; d is the difference."""
from itertools import permutations

PARAMS = {'d': 675}
ANSWER = 709
VARIANTS = [{'d': 8157}]


def solve(d=675):
    new = dict(zip('7259360814', '1628574390'))
    good = [t for p in permutations('0123456789', 4) for t in [''.join(new[c] for c in p)] if p[0] != '0' and t[0] != '0' and int(t) - int(''.join(p)) == d]
    assert len(good) == 1
    return int(good[0][:3])


def check(d=675):
    august, september = '7259360814', '1628574390'
    found = []
    for n in range(1000, 10000 - d):
        if len(set(str(n))) == 4 and str(n).translate(str.maketrans(august, september)) == str(n + d):
            found.append((n + d) // 10)
    return found[0] if len(found) == 1 else None
