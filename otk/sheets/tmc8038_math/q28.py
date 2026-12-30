"""ข้อ 28 — 43 + 11 + 23 − 6 − 5 − 3 + 1 = 64 pupils take part, so 447 − 64 = 383 do not.

``check`` fills the regions of the diagram; total is the 447 and all3 the number in all three."""
PARAMS = {'total': 447, 'all3': 1}
ANSWER = 383
VARIANTS = [{'total': 447, 'all3': 2}]


def solve(total=447, all3=1):
    return total - (43 + 11 + 23 - 6 - 5 - 3 + all3)


def check(total=447, all3=1):
    mc, me, ec = 6 - all3, 5 - all3, 3 - all3
    m, e, c = 43 - mc - me - all3, 11 - me - ec - all3, 23 - mc - ec - all3
    assert min(m, e, c, mc, me, ec) >= 0
    return total - m - e - c - mc - me - ec - all3

