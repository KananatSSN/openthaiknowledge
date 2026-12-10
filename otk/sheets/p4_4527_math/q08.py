"""ข้อ 8 — from 20.00 to 06.30 the next morning is 10 h 30 min (option 1).

Each amount is (hours, minutes) (to midnight, then the morning), 60 small units to a big one. The answer is the result as (hours, minutes) (to midnight, then the morning). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(24, 0), (20, 0), (6, 30)], 'signs': [1, -1, 1], 'base': 60, 'mult': 1, 'div': 1}
ANSWER = (10, 30)
VARIANTS = [{'terms': [(24, 0), (21, 15), (6, 30)]}, {'terms': [(24, 0), (20, 0), (5, 45)]}, {'terms': [(24, 0), (22, 40), (7, 5)]}]


def solve(terms=[(24, 0), (20, 0), (6, 30)], signs=[1, -1, 1], base=60, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(24, 0), (20, 0), (6, 30)], signs=[1, -1, 1], base=60, mult=1, div=1):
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
