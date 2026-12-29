"""ข้อ 1 — [(q → p) ∨ ~r] is true, so statement 2 has the value of r, which is not given.

``check`` runs through the truth tables and small universes."""
from math import sqrt

PARAMS = {'r': None}                            # the value of r, when it is given
ANSWER = '2'
VARIANTS = [{'r': True}]


def solve(r=None):
    return 'ไม่มี' if r else '2'


def check(r=None):
    B = (True, False)

    def imp(a, b):
        return not a or b
    one = all((not (p and not s) or not q) == imp(q, s or not p) for p in B for q in B for s in B)
    two = all((imp(False, True) or not s) == s for s in (B if r is None else (r,)))
    three = all(3 - x >= 0 and sqrt(3 - x) >= 0 for x in range(4))
    N = range(1, 200)
    four = imp(any(x * x - 1 >= 1 for x in N) and all(x + 1 >= 0 for x in N), all(2 / x < 0 for x in N)) is False
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
