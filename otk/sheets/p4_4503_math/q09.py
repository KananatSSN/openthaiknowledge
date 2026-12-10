"""ข้อ 9 — 5 trips of 3 months 20 days, counting 30 days to a month, take 18 months 10 days (option 3).

Each amount is (months, days), 30 small units to a big one. The answer is the result as (months, days). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(3, 20)], 'signs': [1], 'base': 30, 'mult': 5, 'div': 1}
ANSWER = (18, 10)
VARIANTS = [{'mult': 4}, {'terms': [(2, 25)]}, {'terms': [(1, 15)], 'mult': 6}]


def solve(terms=[(3, 20)], signs=[1], base=30, mult=5, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(3, 20)], signs=[1], base=30, mult=5, div=1):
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
