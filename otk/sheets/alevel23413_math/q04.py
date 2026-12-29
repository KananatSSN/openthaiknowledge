"""ข้อ 4 — ณัชชา was absent, so it rained (contrapositive), and ณิชา was not absent: option 5.

The parameters say who was absent (ณัชชา, ณิชา). ``check`` lists the cases that fit."""
from itertools import product

PARAMS = {'nat': True, 'ni': False}
ANSWER = 'วันนี้ฝนตกและณิชาไม่ขาดเรียน'
VARIANTS = [{'ni': True}]


def solve(nat=True, ni=False):
    assert nat                                   # only then is the rain settled
    return 'วันนี้ฝนตกและณิชา' + ('ขาดเรียน' if ni else 'ไม่ขาดเรียน')


def check(nat=True, ni=False):
    rows = [(rain, a, b) for rain, a, b in product((True, False), repeat=3)
            if (a, b) == (nat, ni) and (rain or not a)]
    options = {'วันนี้ฝนไม่ตกและณัชชาขาดเรียน': lambda r, a, b: not r and a,
               'วันนี้ฝนไม่ตกและณิชาไม่ขาดเรียน': lambda r, a, b: not r and not b,
               'วันนี้ฝนไม่ตกและณัชชาไม่ขาดเรียน': lambda r, a, b: not r and not a,
               'วันนี้ฝนตกและณิชาขาดเรียน': lambda r, a, b: r and b,
               'วันนี้ฝนตกและณิชาไม่ขาดเรียน': lambda r, a, b: r and not b}
    return ', '.join(o for o, f in options.items() if all(f(*row) for row in rows))
