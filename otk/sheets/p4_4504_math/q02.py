"""ข้อ 2 — 20 minutes after 6.45 is 7.05 (option 4).

Each amount is a clock time (hours, minutes), 60 small units to a big one. The answer is the result as a clock time (hours, minutes). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(6, 45), (0, 20)], 'signs': [1, 1], 'base': 60, 'mult': 1, 'div': 1}
ANSWER = (7, 5)
VARIANTS = [{'terms': [(6, 45), (0, 35)]}, {'terms': [(6, 30), (0, 20)]}, {'terms': [(9, 55), (1, 10)]}]


def solve(terms=[(6, 45), (0, 20)], signs=[1, 1], base=60, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(6, 45), (0, 20)], signs=[1, 1], base=60, mult=1, div=1):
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
