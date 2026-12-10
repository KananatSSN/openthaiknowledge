"""ข้อ 19 — from 15.20 to 17.30 is 2 h 10 min (option 3).

Each amount is (hours, minutes), 60 small units to a big one. The answer is the result as (hours, minutes). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(17, 30), (15, 20)], 'signs': [1, -1], 'base': 60, 'mult': 1, 'div': 1}
ANSWER = (2, 10)
VARIANTS = [{'terms': [(17, 50), (15, 20)]}, {'terms': [(17, 30), (14, 55)]}, {'terms': [(9, 5), (8, 40)]}]


def solve(terms=[(17, 30), (15, 20)], signs=[1, -1], base=60, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(17, 30), (15, 20)], signs=[1, -1], base=60, mult=1, div=1):
    big, small = 0, 0
    for s, (b, m) in zip(signs, terms):
        for _ in range(mult):
            big, small = big + s * b, small + s * m
            while small >= base:
                big, small = big + 1, small - base
            while small < 0:
                big, small = big - 1, small + base
    if div != 1:
        qb, rb = divmod(big, div)
        qs, rs = divmod(rb * base + small, div)
        if rs:
            return None
        big, small = qb, qs
    return (big, small)
