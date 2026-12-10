"""ข้อ 2 — 1,125 kg + 847 kg = 1,972 kg = 1 ton 972 kg (option 4).

Each amount is (tons, kilograms), 1000 small units to a big one. The answer is the result as (tons, kilograms). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(0, 1125), (0, 847)], 'signs': [1, 1], 'base': 1000, 'mult': 1, 'div': 1}
ANSWER = (1, 972)
VARIANTS = [{'terms': [(0, 1125), (0, 975)]}, {'terms': [(0, 650), (0, 280)]}, {'terms': [(0, 2400), (0, 1830)]}]


def solve(terms=[(0, 1125), (0, 847)], signs=[1, 1], base=1000, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(0, 1125), (0, 847)], signs=[1, 1], base=1000, mult=1, div=1):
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
