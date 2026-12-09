"""ข้อ 25 — ก: 4 entries × 6 exits; ข: 2 × 4; ค: 7 entries (not ก's) × 7 exits (not ข's): 4·6·2·4·7·7 = 9408 = 2⁶ · 3 · 7².

The answer is the count. ``check`` tries every choice of doors."""

PARAMS = {'doors': 8}
ANSWER = 9408
VARIANTS = [{'doors': 6}, {'doors': 10}, {'doors': 9}]


def solve(doors=8):
    D = range(1, doors + 1)
    ka_in = sum(1 for d in D if d % 2 == 0)
    ka_out = sum(1 for d in D if d % 3)
    kb_in = sum(1 for d in D if d % 3 == 0)
    kb_out = sum(1 for d in D if d % 2)
    return ka_in * ka_out * kb_in * kb_out * (doors - 1) * (doors - 1)


def check(doors=8):
    from itertools import product
    D = range(1, doors + 1)
    n = 0
    for ai, ao, bi, bo in product(D, repeat=4):
        if ai % 2 == 0 and ao % 3 and bi % 3 == 0 and bo % 2:
            n += sum(1 for ci in D if ci != ai) * sum(1 for co in D if co != bo)
    return n
