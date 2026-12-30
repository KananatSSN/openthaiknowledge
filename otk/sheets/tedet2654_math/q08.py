"""ข้อ 8 — Nat 15, Tony 30, Leo 27, so Dream 18.

``check`` tries all orders; b lists the buses."""
from itertools import permutations

PARAMS = {'b': (4, 15, 18, 27, 30)}
ANSWER = 18
VARIANTS = [{'b': (4, 15, 12, 27, 30)}]


def solve(b=(4, 15, 18, 27, 30)):
    nat = next(v for v in b if '1' in str(v) and 2 * v in b)
    rest = [v for v in b if v not in (nat, 2 * nat)]
    leo = max(v for v in rest if v // 10 + v % 10 == 9)
    return max(v for v in rest if v % 3 == 0 and v < leo)


def check(b=(4, 15, 18, 27, 30)):
    found = {dream for nat, dream, leo, pond, tony in permutations(b) if '1' in str(nat) and dream % 3 == 0 and leo > dream and sum(map(int, str(leo))) == 9 and tony == nat + nat}
    return found.pop() if len(found) == 1 else None

