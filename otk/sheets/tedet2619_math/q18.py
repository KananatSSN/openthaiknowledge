"""ข้อ 18 — John, Mary, Mario, Sara, Thomas. The answer is the option number.

``check`` tries all orders; o lists the options."""
from itertools import permutations

PARAMS = {'o': ('Thomas', 'John', 'Mary', 'Mario', 'Sara')}
ANSWER = 5
VARIANTS = [{'o': ('Thomas', 'Sara', 'Mary', 'Mario', 'John')}]


def solve(o=('Thomas', 'John', 'Mary', 'Mario', 'Sara')):
    line = [None] * 5
    line[4], line[0], line[1] = 'Thomas', 'John', 'Mary'
    line[2], line[3] = 'Mario', 'Sara'
    return o.index(line[-2]) + 1


def check(o=('Thomas', 'John', 'Mary', 'Mario', 'Sara')):
    found = {t[3] for t in permutations(o) if t[4] == 'Thomas' and t[0] == 'John' and t[1] == 'Mary' and t.index('Sara') > t.index('Mario')}
    return o.index(found.pop()) + 1 if len(found) == 1 else None

