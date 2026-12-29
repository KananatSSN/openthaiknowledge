"""ข้อ 14 — (x − 1)²/9 + (y + 1)²/4 = 1 crosses both axes; c = √5.

``check`` counts the crossings and finds a focus by its distances."""
PARAMS = {'k': -23}
ANSWER = '(2)'
VARIANTS = [{'k': 4}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(k=-23):
    s = 13 - k
    return _label(s / 4 == 1 and s / 9 == 1, s * 5 == 36 * 5)


def check(k=-23):
    # one crossing with y = 0 and one with x = 0 would mean touching
    touch = 64 - 16 * k == 0 and 18 ** 2 - 36 * k == 0
    a, b = ((13 - k) / 4) ** 0.5, ((13 - k) / 9) ** 0.5
    lo, hi = 0.0, a
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if (c * c + b * b) ** 0.5 < a else (lo, c)
    return _label(touch, abs(2 * lo - 2 * 5 ** 0.5) < 1e-9)
