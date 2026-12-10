"""ข้อ 14 — 3,485 baht 75 satang − 1,579 baht 50 satang = 1,906 baht 25 satang (option 2).

Each amount is (baht, satang), 100 small units to a big one. The answer is the result as (baht, satang). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(3485, 75), (1579, 50)], 'signs': [1, -1], 'base': 100, 'mult': 1, 'div': 1}
ANSWER = (1906, 25)
VARIANTS = [{'terms': [(3485, 25), (1579, 50)]}, {'terms': [(4000, 0), (1579, 50)]}, {'terms': [(75, 50), (24, 75)]}]


def solve(terms=[(3485, 75), (1579, 50)], signs=[1, -1], base=100, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(3485, 75), (1579, 50)], signs=[1, -1], base=100, mult=1, div=1):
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
