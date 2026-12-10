"""ข้อ 21 — 5 l 500 ml − 3 l 350 ml = 2 l 150 ml.

Each amount is (litres, millilitres), 1000 small units to a big one. The answer is the result as (litres, millilitres). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(5, 500), (3, 350)], 'signs': [1, -1], 'base': 1000, 'mult': 1, 'div': 1}
ANSWER = (2, 150)
VARIANTS = [{'terms': [(5, 500), (3, 750)]}, {'terms': [(8, 0), (3, 350)]}, {'terms': [(2, 45), (1, 90)]}]


def solve(terms=[(5, 500), (3, 350)], signs=[1, -1], base=1000, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(5, 500), (3, 350)], signs=[1, -1], base=1000, mult=1, div=1):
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
