"""ข้อ 19 — P(x) is always true; Q(x) is true exactly for x > −1. So ก is ∃∼Q (true) → ∃∼P (false), false, not true;
ข is true → false, false as stated; ค is true → true. ข and ค are right.

The universe is lo, …, hi. ``check`` evaluates the printed conditions for each member."""
PARAMS = {'lo': -3, 'hi': 3}
ANSWER = 'ขค'
VARIANTS = [{'lo': 0}, {'hi': -1}, {'lo': -1, 'hi': 2}]


def solve(lo, hi):
    some_not_q, some_q = lo <= -1, hi >= 0
    a = not some_not_q                                   # ∃∼P is false
    b = some_q                                           # ∀∼Q must be false
    c = some_q
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t) or 'ไม่มี'


def check(lo, hi):
    U = range(lo, hi + 1)
    P, Q = (lambda x: abs(x) >= x), (lambda x: abs(x) < abs(x + 1) + 1)
    first = not any(not Q(x) for x in U) or any(not P(x) for x in U)
    second = not all(P(x) for x in U) or all(not Q(x) for x in U)
    third = not any(P(x) for x in U) or any(Q(x) for x in U)
    return ''.join(n for n, t in zip('กขค', (first, not second, third)) if t) or 'ไม่มี'
