"""ข้อ 2 — P holds for 2 and 3, Q for all four members and R for none, so ∀x[P → Q] → ∃x[R] is true → false: choice 2.

The universe is lo, …, hi. The answer lists the false choices. ``check`` evaluates the printed conditions."""
import math

PARAMS = {'lo': 1, 'hi': 4}
ANSWER = (2,)
VARIANTS = [{'hi': 7}, {'lo': 2, 'hi': 3}, {'lo': 4, 'hi': 8}, {'lo': 6, 'hi': 9}]


def solve(lo, hi):
    all_p = lo >= 2 and hi <= 3
    some_p = lo <= 3 and hi >= 2
    some_r = hi >= 6                                     # √(x − 1) < x − 3 needs √(x − 1) > 2
    # Q is true for every whole number x ≥ 1
    truth = (True, some_r, not some_r, not some_r or some_p, True)
    assert not all_p or some_p
    return tuple(i for i, t in enumerate(truth, 1) if not t)


def check(lo, hi):
    U = range(lo, hi + 1)
    P = lambda x: abs(x - 2) + abs(x - 3) == 1
    Q = lambda x: x * (x + 1) > 1
    R = lambda x: math.sqrt(x - 1) < x - 3
    truth = (not all(map(P, U)) or all(map(Q, U)), not all(not P(x) or Q(x) for x in U) or any(map(R, U)),
             all(map(Q, U)) == all(not R(x) for x in U), not any(map(R, U)) or any(map(P, U)),
             any(not Q(x) or P(x) for x in U) or all(map(Q, U)))
    return tuple(i for i, t in enumerate(truth, 1) if not t)
