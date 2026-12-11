"""ข้อ 18 — 43 people keep at least one pet; 22 keep exactly two and 5 all three, so 16 keep one. |D| + |C| + |R| counts each
person once per pet: 16 + 2 · 22 + 3 · 5 = 75, so |R| = 75 − 30 − 25 = 20.

The answer is |R|. ``check`` searches the seven Venn regions for any filling with these totals and collects
|R|."""

from itertools import product

PARAMS = {'total': 50, 'none': 7, 'all3': 5, 'two': 22, 'D': 30, 'C': 25}
ANSWER = 20
VARIANTS = [{'none': 10}, {'two': 18, 'D': 28}, {'total': 40, 'none': 3, 'all3': 4, 'two': 15, 'D': 20, 'C': 18}]


def solve(total=50, none=7, all3=5, two=22, D=30, C=25):
    one = total - none - two - all3
    return one + 2 * two + 3 * all3 - D - C


def check(total=50, none=7, all3=5, two=22, D=30, C=25):
    one = total - none - two - all3
    rs = set()
    for dc, dr in product(range(two + 1), repeat=2):
        cr = two - dc - dr
        if cr < 0:
            continue
        d_only = D - dc - dr - all3
        c_only = C - dc - cr - all3
        r_only = one - d_only - c_only
        if min(d_only, c_only, r_only) < 0:
            continue
        rs.add(r_only + dr + cr + all3)
    return rs.pop() if len(rs) == 1 else None
