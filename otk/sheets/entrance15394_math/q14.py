"""ข้อ 14 — Foci (1, 5), (1, −1); a curve from (1, −1) through (5, 2) has 16 = 4p·3, so 4p = 16/3.

``check`` tests the points in all four pairs."""
PARAMS = {'tall': True}                         # 25(x − 1)² + 16(y − 2)² = 400, or 16 and 25 exchanged
ANSWER = '1'
VARIANTS = [{'tall': False}]


def solve(tall=True):
    return '1' if tall else '3'


def check(tall=True):
    foci = {(1, 5), (1, -1)} if tall else {(4, 2), (-2, 2)}
    ends = ((5, 2), (-3, 2)) if tall else ((1, 6), (1, -2))
    ok = []
    for i, (up, q) in enumerate(((True, 16 / 3), (True, 25 / 3), (False, 16 / 3), (False, 25 / 3)), 1):
        v = {(1, -1), (1, 5)} if up else {(-2, 2), (4, 2)}
        if up:
            on = all(abs((x - 1) ** 2 - q * (y + 1)) < 1e-9 and abs((x - 1) ** 2 + q * (y - 5)) < 1e-9 for x, y in ends)
        else:
            on = all(abs((y - 2) ** 2 - q * (x + 2)) < 1e-9 and abs((y - 2) ** 2 + q * (x - 4)) < 1e-9 for x, y in ends)
        if v == foci and on:
            ok.append(str(i))
    return ', '.join(ok)
