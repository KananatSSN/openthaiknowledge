"""ข้อ 14 — ก says 2|v⃗|² < 2u⃗·v⃗, false for v⃗ = u⃗. ข is Pythagoras: true.

ก reads |u⃗ − v⃗|² < p|u⃗|² + q|v⃗|² and ข has the dot product ``dot`` in place of 0. The answer is (ก, ข). ``check`` tries small vectors."""
PARAMS = {'p': 1, 'q': -1, 'dot': 0}
ANSWER = (False, True)
VARIANTS = [{'dot': 2}, {'p': 3, 'q': 3}, {'p': 2, 'q': 2, 'dot': -1}]


def solve(p, q, dot):
    # (p − 1)u² + 2u·v + (q − 1)v² > 0 for all u, v ≠ 0: positive definite
    return p > 1 and q > 1 and (p - 1) * (q - 1) > 1, dot == 0


def check(p, q, dot):
    R = range(-4, 5)
    vs = [(a, b) for a in R for b in R if (a, b) != (0, 0)]
    first = second = True
    for u in vs:
        for v in vs:
            gap = (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2
            uu, vv = u[0] ** 2 + u[1] ** 2, v[0] ** 2 + v[1] ** 2
            first &= gap < p * uu + q * vv
            if u[0] * v[0] + u[1] * v[1] == dot:
                second &= gap == uu + vv
    return first, second
