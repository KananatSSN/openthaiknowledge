"""ข้อ 8 — f + g = |x − c| − c is a V: two values of x give one height, so it is not 1–1.

``check`` tests a grid."""
PARAMS = {'c': -2}                              # a number with c < 0; for c = 0 statement 1 fails too
ANSWER = '2'
VARIANTS = [{'c': 0}]


def solve(c=-2):
    return '2' if c < 0 else '1, 2'


def check(c=-2):
    X = [k / 4 for k in range(-80, 81)]
    y = [abs(x - c) - c for x in X]
    t = (all(a != b for a, b in zip(X, y)), len(set(y)) == len(y), len(y) == len(X), len(set(y)) < len(y))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
