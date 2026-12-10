"""ข้อ 10 — 31 y 6 m − 22 y 8 m = 8 y 10 m (option 2).

Each amount is (years, months), 12 small units to a big one. The answer is the result as (years, months). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(31, 6), (22, 8)], 'signs': [1, -1], 'base': 12, 'mult': 1, 'div': 1}
ANSWER = (8, 10)
VARIANTS = [{'terms': [(31, 6), (20, 3)]}, {'terms': [(35, 1), (22, 8)]}, {'terms': [(14, 0), (9, 7)]}]


def solve(terms=[(31, 6), (22, 8)], signs=[1, -1], base=12, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(31, 6), (22, 8)], signs=[1, -1], base=12, mult=1, div=1):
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
