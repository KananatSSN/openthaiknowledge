"""ข้อ 13 — ก: turning the three factors round keeps the value. ข: squaring gives |u⃗|² + |v⃗|² = |v⃗|² + |w⃗|² + 2v⃗·w⃗, so v⃗·w⃗ = 0. Both
are right.

``swap`` writes v⃗ × u⃗ in ก, and ``perp`` = False drops the condition u⃗ ⊥ v⃗ in ข. ``check`` goes through all vectors with parts
−1, 0, 1."""
from itertools import product

PARAMS = {'swap': False, 'perp': True}
ANSWER = 'กข'
VARIANTS = [{'swap': True}, {'perp': False}, {'swap': True, 'perp': False}]


def solve(swap, perp):
    return ('' if swap else 'ก') + ('ข' if perp else '') or 'ไม่มี'


def check(swap, perp):
    dot = lambda a, b: a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    space = list(product((-1, 0, 1), repeat=3))
    first = second = True
    for u, v in product(space, repeat=2):
        uv = cross(v, u) if swap else cross(u, v)
        gap = [a - b for a, b in zip(u, v)]
        side = dot(gap, gap)
        for w in space:
            first &= dot(u, cross(v, w)) == dot(w, uv)
            total = [a + b for a, b in zip(v, w)]
            if dot(u, u) == dot(w, w) and side == dot(total, total) and (dot(u, v) == 0 or not perp):
                second &= dot(v, w) == 0
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
