"""ข้อ 15 — Legs 1/3 and 1/4, hypotenuse 5/12: r = 1/12, centre (1/12, 1/12), touching the line at (2/15, 3/20).

``check`` finds r where the distances to the three sides agree."""
PARAMS = {'c': 1}                               # 3x + 4y = c
ANSWER = '4'
VARIANTS = [{'c': 6}]


def _list(r):
    t = (r > 1 / 6 + 1e-9, abs(2 * r - 1 / 6) < 1e-9 and abs(r * r - 1 / 72) < 1e-9, abs(r - 1 / 2) < 1e-9,
         abs((2 / 15 - r) ** 2 + (3 / 20 - r) ** 2 - r * r) < 1e-9)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def solve(c=1):
    return _list((c / 3 + c / 4 - 5 * c / 12) / 2)


def check(c=1):
    lo, hi = 0.0, c / 7                         # (r, r) inside the triangle
    for _ in range(100):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if r < (c - 7 * r) / 5 else (lo, r)
    return _list(lo)
