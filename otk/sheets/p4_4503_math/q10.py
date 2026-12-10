"""ข้อ 10 — 8 h 45 min for 7 baskets is 1 h 15 min each (option 1).

Each amount is (hours, minutes), 60 small units to a big one. The answer is the result as (hours, minutes). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing and dividing big units first, then the remainder with the small units."""

PARAMS = {'terms': [(8, 45)], 'signs': [1], 'base': 60, 'mult': 1, 'div': 7}
ANSWER = (1, 15)
VARIANTS = [{'div': 5}, {'terms': [(10, 30)]}, {'terms': [(5, 36)], 'div': 8}]


def solve(terms=[(8, 45)], signs=[1], base=60, mult=1, div=7):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(8, 45)], signs=[1], base=60, mult=1, div=7):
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
