"""ข้อ 30 — with corners 300 (top left) and 200 (top right), 100 bottom middle and m bottom right: the centre c satisfies 300 + (2c − 100) + 200 = 3c, so c = 400 and m = 2c − 300 = 500 (option 2).

The answer is m. ``solve`` uses the hint (every line through the centre sums to 3c); ``check`` tries centres and fills the whole square, testing all eight lines."""

PARAMS = {'tl': 300, 'tr': 200, 'bm': 100}
ANSWER = 500
VARIANTS = [{'tl': 320}, {'tr': 180}, {'tl': 8, 'tr': 4, 'bm': 3}]


def solve(tl=300, tr=200, bm=100):
    c = tl + tr - bm
    return 2 * c - tl


def check(tl=300, tr=200, bm=100):
    for c in range(-10000, 10000):
        s = 3 * c
        tm = s - tl - tr
        br = s - tl - c
        bl = s - tr - c
        ml = s - tl - bl
        mr = s - tr - br
        g = [[tl, tm, tr], [ml, c, mr], [bl, bm, br]]
        lines = g + [list(r) for r in zip(*g)] + [[tl, c, br], [tr, c, bl]]
        if all(sum(ln) == s for ln in lines):
            return br
    return None
