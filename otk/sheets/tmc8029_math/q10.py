"""ข้อ 10 — Four dogs with at least 3 skewers would need 12, so one has fewer than 3; 5 + 2 + 2 + 2, 5 + 4 + 1 + 1, 3 + 3 + 3 + 2 and 8 + 1 + 1 + 1 refute the others.

``check`` lists all ways of sharing; n is the 11 skewers."""
from itertools import product

PARAMS = {'n': 11}
ANSWER = 'D'
VARIANTS = [{'n': 13}]


def solve(n=11):
    # D: n < 12; C: n > 12; E fails for n − 3, 1, 1, 1, A for n − 6, 2, 2, 2 and B for n − 6, 4, 1, 1
    return ', '.join(k for k, ok in (('C', n > 12), ('D', n < 12)) if ok) or 'ไม่มี'


def check(n=11):
    rows = [r for r in product(range(1, n), repeat=4) if sum(r) == n]
    good = (all(1 in r for r in rows), all(3 in r for r in rows), all(max(r) > 3 for r in rows),
            all(min(r) < 3 for r in rows), all(sum(v > 1 for v in r) >= 2 for r in rows))
    return ', '.join(k for k, ok in zip('ABCDE', good) if ok) or 'ไม่มี'

