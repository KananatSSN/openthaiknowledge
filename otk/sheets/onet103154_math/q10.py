"""ข้อ 10 — Every subset of a finite set is finite, so option 3 is the false one.

``a_finite`` says whether A is finite; B is infinite. The answer lists the false options by number.
``check`` reads the sizes of subsets of a finite set by listing them."""
from itertools import combinations

PARAMS = {'a_finite': True}
ANSWER = '3'
VARIANTS = [{'a_finite': False}]


def solve(a_finite=True):
    options = (True, True, not a_finite, True)      # the empty set is a finite subset of any set
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t) or 'ไม่มี'


def check(a_finite=True):
    limit = 5
    sizes = {len(c) for k in range(limit + 1) for c in combinations(range(limit), k)}
    largest = max(sizes) if a_finite else float('inf')
    options = (min(sizes) == 0, True, largest == float('inf'), True)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t) or 'ไม่มี'
