"""ข้อ 12 — Four subjects with at least 8 days each would need 32 days, so one has fewer than 8; the other options fail for 6, 6, 6, 13 or
7, 8, 8, 8 days.

``check`` lists all plans; days is the 31."""
from itertools import product

PARAMS = {'days': 31}
ANSWER = 'D'
VARIANTS = [{'days': 33}]


def solve(days=31):
    # E: four subjects with at most 8 days reach 32; D: at least 8 days each need 32
    return ', '.join(k for k, ok in (('D', days < 32), ('E', days > 32)) if ok) or 'ไม่มี'


def check(days=31):
    plans = [p for p in product(range(6, days), repeat=4) if sum(p) == days]
    good = (all(sum(v > 6 for v in p) >= 3 for p in plans), all(sum(v > 7 for v in p) >= 2 for p in plans), all(8 in p for p in plans),
            all(min(p) < 8 for p in plans), all(max(p) > 8 for p in plans))
    return ', '.join(k for k, ok in zip('ABCDE', good) if ok) or 'ไม่มี'
