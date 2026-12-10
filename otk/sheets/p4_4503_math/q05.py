"""ข้อ 5 — 180 h + 90 h = 270 h = 11 days 6 hours (option 4).

Each amount is (days, hours), 24 small units to a big one. The answer is the result as (days, hours). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(0, 180), (0, 90)], 'signs': [1, 1], 'base': 24, 'mult': 1, 'div': 1}
ANSWER = (11, 6)
VARIANTS = [{'terms': [(0, 180), (0, 75)]}, {'terms': [(0, 100), (0, 90)]}, {'terms': [(0, 50), (0, 49)]}]


def solve(terms=[(0, 180), (0, 90)], signs=[1, 1], base=24, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(0, 180), (0, 90)], signs=[1, 1], base=24, mult=1, div=1):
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
