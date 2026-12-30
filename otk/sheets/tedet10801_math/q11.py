"""ข้อ 11 — 27 litres and 940 ml.

``check`` pours wash by wash; r is the number of rinses."""
PARAMS = {'r': 3}
ANSWER = 913
VARIANTS = [{'r': 2}]


def solve(r=3):
    litres, ml = divmod(12100 + r * 5280, 1000)
    return ml - litres


def check(r=3):
    litres, ml = 12, 100
    for _ in range(r):
        litres, ml = litres + 5, ml + 280
        if ml >= 1000:
            litres, ml = litres + 1, ml - 1000
    return ml - litres

