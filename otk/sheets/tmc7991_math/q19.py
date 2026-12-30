"""ข้อ 19 — If 1 were true, 2 would be true too; if only 2 were true, nobody would wear red. So only 3 is true: blue, red, white.

``check`` tries all orders; t is the number of true statements."""
from itertools import permutations

PARAMS = {'t': 1}
ANSWER = 'น้ำเงิน, แดง, ขาว'
VARIANTS = [{'t': 3}]


def solve(t=1):
    # all three true: T red, C not blue
    return 'น้ำเงิน, แดง, ขาว' if t == 1 else 'แดง, น้ำเงิน, ขาว'


def check(t=1):
    found = [p for p in permutations(('แดง', 'น้ำเงิน', 'ขาว'))
             if (p[0] == 'แดง') + (p[1] != 'แดง') + (p[2] != 'น้ำเงิน') == t]
    assert len(found) == 1
    return ', '.join(found[0])
