"""ข้อ 11 — a ∗ 8 = a. The inverse of a is 16 − a, and ∗ is commutative and associative.

``check`` tries whole numbers."""
PARAMS = {'k': 8}                               # a + b − k
ANSWER = '2'
VARIANTS = [{'k': 0}]


def solve(k=8):
    return '2' if k == 8 else '3' if k == 0 else 'ไม่มี'


def check(k=8):
    def op(a, b):
        return a + b - k
    V = range(-20, 21)
    e = next(e for e in V if all(op(a, e) == a == op(e, a) for a in V))
    t = (op(op(2, 3), 4) != op(2, op(3, 4)), e == 8, all(op(a, -a) == e for a in V), any(op(a, b) != op(b, a) for a in V for b in V))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
