"""ข้อ 8 — 6 l 200 ml − 3 l 500 ml = 2 l 700 ml (option 2).

Each amount is (litres, millilitres), 1000 small units to a big one. The answer is the result as (litres, millilitres). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(6, 200), (3, 500)], 'signs': [1, -1], 'base': 1000, 'mult': 1, 'div': 1}
ANSWER = (2, 700)
VARIANTS = [{'terms': [(6, 200), (2, 900)]}, {'terms': [(7, 0), (3, 500)]}, {'terms': [(10, 50), (4, 75)]}]


def solve(terms=[(6, 200), (3, 500)], signs=[1, -1], base=1000, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(6, 200), (3, 500)], signs=[1, -1], base=1000, mult=1, div=1):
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
