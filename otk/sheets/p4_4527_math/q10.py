"""ข้อ 10 — 1 h 20 min after 08.30 is 09.50 (option 4).

Each amount is a clock time (hours, minutes), 60 small units to a big one. The answer is the result as a clock time (hours, minutes). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(8, 30), (1, 20)], 'signs': [1, 1], 'base': 60, 'mult': 1, 'div': 1}
ANSWER = (9, 50)
VARIANTS = [{'terms': [(8, 30), (1, 45)]}, {'terms': [(9, 15), (1, 20)]}, {'terms': [(13, 40), (2, 35)]}]


def solve(terms=[(8, 30), (1, 20)], signs=[1, 1], base=60, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(8, 30), (1, 20)], signs=[1, 1], base=60, mult=1, div=1):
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
