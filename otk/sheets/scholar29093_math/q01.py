"""ข้อ 1 — The equivalence rules out p = F, q = T, r = F and p = r = T; in every other row both statements are true.

``check`` goes through the truth table; ``want`` is the truth value of the equivalence."""
from itertools import product

PARAMS = {'want': True}
ANSWER = 'ก. จริง; ข. จริง'
VARIANTS = [{'want': False}]


def solve(want=True):
    # ~p → (q → r) fails only at (F, T, F); r → (q → ~p) only at (T, T, T); the equivalence fails there and at (T, F, T)
    excluded = {(False, True, False), (True, True, True), (True, False, True)}
    rows = [t for t in product((True, False), repeat=3) if (t not in excluded) == want]
    words = []
    for bad in ((False, True, False), (True, True, True)):
        words.append('จริง' if bad not in rows else 'เท็จ' if rows == [bad] else 'สรุปไม่ได้')
    return f'ก. {words[0]}; ข. {words[1]}'


def check(want=True):
    def implies(a, b):
        return not a or b
    first, second = set(), set()
    for p, q, r in product((True, False), repeat=3):
        if ((implies(q, p) or implies(not p, r)) == (not p or not r)) == want:
            first.add(implies(not p, implies(q, r)))
            second.add(implies(r, implies(q, not p)))
    word = {(True,): 'จริง', (False,): 'เท็จ', (False, True): 'สรุปไม่ได้'}
    return f'ก. {word[tuple(sorted(first))]}; ข. {word[tuple(sorted(second))]}'
