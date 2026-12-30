"""ข้อ 12 — Four teams with at least 3 goals would need 12; 3 + 3 + 3 + 2 and 8 + 1 + 1 + 1 refute the two others: only statement 1 always holds.

``check`` lists all results; n is the 11 goals."""
from itertools import product

PARAMS = {'n': 11}
ANSWER = '1'
VARIANTS = [{'n': 13}]


def solve(n=11):
    # 1: n < 12; 2: n > 12; 3 fails for n − 3, 1, 1, 1
    return ', '.join(k for k, ok in (('1', n < 12), ('2', n > 12)) if ok) or 'ไม่มี'


def check(n=11):
    rows = [r for r in product(range(1, n), repeat=4) if sum(r) == n]
    good = (all(min(r) < 3 for r in rows), all(max(r) > 3 for r in rows), all(sum(v > 2 for v in r) >= 2 for r in rows))
    return ', '.join(k for k, ok in zip('123', good) if ok) or 'ไม่มี'
