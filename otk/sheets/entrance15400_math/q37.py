"""ข้อ 37 — The projection of OB on OA is (36 − 20)/25 = 16/25 of OA.

``check`` moves along OA until the angle at C is right."""
PARAMS = {'y': 5}                               # OB = 12i + yj
ANSWER = '3'
VARIANTS = [{'y': -11}]
_O = (5 / 16, 16 / 5, 16 / 25, 25 / 16)


def _pick(t):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o - t) < 1e-9)


def solve(y=5):
    return _pick((36 - 4 * y) / 25)


def check(y=5):
    lo, hi = -50.0, 50.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 3 * (12 - 3 * t) - 4 * (y + 4 * t) > 0 else (lo, t)
    return _pick(lo)
