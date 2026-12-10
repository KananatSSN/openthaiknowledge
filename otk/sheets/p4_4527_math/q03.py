"""ข้อ 3 — 10 y 9 m + 2 y 3 m = 13 y 0 m (option 2).

Each amount is (years, months), 12 small units to a big one. The answer is the result as (years, months). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(10, 9), (2, 3)], 'signs': [1, 1], 'base': 12, 'mult': 1, 'div': 1}
ANSWER = (13, 0)
VARIANTS = [{'terms': [(10, 9), (2, 7)]}, {'terms': [(8, 4), (2, 3)]}, {'terms': [(11, 11), (3, 11)]}]


def solve(terms=[(10, 9), (2, 3)], signs=[1, 1], base=12, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(10, 9), (2, 3)], signs=[1, 1], base=12, mult=1, div=1):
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
