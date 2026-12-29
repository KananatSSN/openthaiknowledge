"""ข้อ 12 — ก cot 2x − cot x = −1/sin 2x, never 0; ข (sin² + cos²)² less 2 sin² cos² is 1 − sin²2x/2.

``check`` evaluates both at many angles."""
from math import cos, pi, sin

PARAMS = {'half': 0.5}
ANSWER = 'ก. เป็นเท็จ และ ข. เป็นจริง'
VARIANTS = [{'half': 1}]


def _say(a, b):
    return ' และ '.join(f'{n}. เป็น{"จริง" if t else "เท็จ"}' for n, t in (('ก', a), ('ข', b)))


def solve(half=0.5):
    return _say(False, half == 2 / 4)


def check(half=0.5):
    ts = [pi * k / 997 for k in range(1, 997)]
    gap = [cos(2 * t) / sin(2 * t) - cos(t) / sin(t) for t in ts]
    # between its poles the difference never gets near 0
    some = min(map(abs, gap)) < 0.5
    every = all(abs(sin(t) ** 4 + cos(t) ** 4 - 1 + half * sin(2 * t) ** 2) < 1e-9 for t in ts)
    return _say(some, every)
