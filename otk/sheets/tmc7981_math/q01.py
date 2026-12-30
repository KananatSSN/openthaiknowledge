"""ข้อ 1 — n(T ∪ M) = 33 and 15 + 10 − 5 = 20 of these lie in C, so 13 are left.

``check`` adds up the regions of the diagram; every is n(T ∩ M ∩ C)."""
PARAMS = {'every': 5}
ANSWER = 13
VARIANTS = [{'every': 7}]


def solve(every=5):
    return 25 + 20 - 12 - (15 + 10 - every)


def check(every=5):
    tm, tc, mc = 12 - every, 15 - every, 10 - every
    only_t, only_m = 25 - every - tm - tc, 20 - every - tm - mc
    assert min(tm, tc, mc, only_t, only_m) >= 0
    return only_t + only_m + tm
