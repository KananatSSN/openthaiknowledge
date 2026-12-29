"""ข้อ 3 — 3m − 1 > 1000 first at m = 334 = 2 · 167.

``check`` writes the terms out."""
PARAMS = {'top': 1000}
ANSWER = '4'
VARIANTS = [{'top': 995}]
_O = (67, 111, 166, 167)


def solve(top=1000):
    m = (top + 1) // 3 + 1
    return ', '.join(str(i) for i, d in enumerate(_O, 1) if m % d == 0)


def check(top=1000):
    m, t = 1, 2
    while t <= top:
        m, t = m + 1, t + 3
    return ', '.join(str(i) for i, d in enumerate(_O, 1) if m % d == 0)
