"""ข้อ 25 — X = {a, b}, Y = {a, c}: A and E are false and I and O are true, so both statements hold.

``check`` goes through all pairs of sets in {0, 1, 2}; size is the greatest size allowed for X."""
from itertools import product

PARAMS = {'size': 3}
ANSWER = '1, 2'
VARIANTS = [{'size': 1}]


def solve(size=3):
    # one member is either in Y or not, so A, E are not both false and I, O not both true
    return '1, 2' if size > 1 else 'ไม่มี'


def check(size=3):
    one = two = False
    for X, Y in product(range(8), repeat=2):
        members = [k for k in range(3) if X >> k & 1]
        if len(members) > size:
            continue
        inside = [bool(Y >> k & 1) for k in members]
        A, some, E, other = all(inside), any(inside), not any(inside), not all(inside)
        one |= not A and not E
        two |= some and other
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok) or 'ไม่มี'
