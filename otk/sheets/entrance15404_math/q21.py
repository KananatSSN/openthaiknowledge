"""ข้อ 21 — f is one-to-one and reaches all of B ("ไปบน"), so the members pair off: as many in A as in B. (The key has 5, which fits "ไปยัง".)

``check`` lists all such functions between small sets."""
from itertools import product

PARAMS = {'onto': True}
ANSWER = '1'
VARIANTS = [{'onto': False}]


def solve(onto=True):
    return '1' if onto else '5'


def check(onto=True):
    good = [True] * 4
    for a in range(1, 4):
        for b in range(1, 4):
            for shift in (0, 5):                # B may share members with A or not
                B = [k + shift for k in range(b)]
                for f in product(B, repeat=a):
                    if len(set(f)) == a and (not onto or set(f) == set(B)):
                        t = (a == b, a > b, b > a, set(range(a)) <= set(B))
                        good = [g and v for g, v in zip(good, t)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if g) or '5'
