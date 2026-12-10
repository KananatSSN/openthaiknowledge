"""ข้อ 7 — 14 l 250 ml − 8 l 120 ml = 6 l 130 ml (option 2).

Each amount is (litres, millilitres), 1000 small units to a big one. The answer is the result as (litres, millilitres). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(14, 250), (8, 120)], 'signs': [1, -1], 'base': 1000, 'mult': 1, 'div': 1}
ANSWER = (6, 130)
VARIANTS = [{'terms': [(14, 250), (8, 480)]}, {'terms': [(16, 50), (8, 120)]}, {'terms': [(5, 0), (2, 375)]}]


def solve(terms=[(14, 250), (8, 120)], signs=[1, -1], base=1000, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(14, 250), (8, 120)], signs=[1, -1], base=1000, mult=1, div=1):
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
