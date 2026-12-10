"""ข้อ 6 — 35 y 2 m − 11 y 10 m = 23 y 4 m (option 2).

Each amount is (years, months), 12 small units to a big one. The answer is the result as (years, months). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(35, 2), (11, 10)], 'signs': [1, -1], 'base': 12, 'mult': 1, 'div': 1}
ANSWER = (23, 4)
VARIANTS = [{'terms': [(35, 2), (9, 10)]}, {'terms': [(32, 5), (11, 10)]}, {'terms': [(40, 0), (12, 7)]}]


def solve(terms=[(35, 2), (11, 10)], signs=[1, -1], base=12, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(35, 2), (11, 10)], signs=[1, -1], base=12, mult=1, div=1):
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
