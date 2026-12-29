"""ข้อ 12 — |4x − 1| = 7 gives 2 and −3/2.

``check`` tests quarters in the equation."""
PARAMS = {'v': 10}
ANSWER = '2'
VARIANTS = [{'v': 14}, {'v': 8}]
_I = ((-1, 3.5), (-2, 2), (-3, 1.5), (-4, 0))


def _pick(xs):
    return ', '.join(str(i) for i, (a, b) in enumerate(_I, 1) if all(a <= x <= b for x in xs)) or 'ไม่มี'


def solve(v=10):
    return _pick([(1 + v - 3) / 4, (1 - v + 3) / 4])


def check(v=10):
    return _pick([k / 4 for k in range(-200, 201) if abs(abs(k - 1) + 3) == v])
