"""ข้อ 11 — In the class 1.75–1.94 the mode is 1.745 + 0.2 · 5/(5 + 8) = 1.82.

``check`` finds the top of the curve from the two crossing lines of the histogram."""
PARAMS = {'near': (25, 22)}                     # the classes beside the highest one
ANSWER = '1'
VARIANTS = [{'near': (29, 10)}, {'near': (22, 25)}]


def _pick(m):
    # 3 (1.85–1.95) and 5 (1.85–1.94) differ only at the end; 5 stays inside the class
    return '1' if 1.75 <= m <= 1.85 else '5' if 1.85 < m <= 1.94 else 'ไม่มี'


def solve(near=(25, 22)):
    a, b = 30 - near[0], 30 - near[1]
    return _pick(1.745 + 0.2 * a / (a + b))


def check(near=(25, 22)):
    lo, hi = 1.745, 1.945                       # from (lo, left) to (hi, 30) and from (lo, 30) to (hi, right)
    for _ in range(60):
        m = (lo + hi) / 2
        t = (m - 1.745) / 0.2
        lo, hi = (m, hi) if near[0] + t * (30 - near[0]) < 30 + t * (near[1] - 30) else (lo, m)
    return _pick(lo)
