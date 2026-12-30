"""ข้อ 2 — 35/40, 36/40 and 34/40: 17/20 < 7/8 < 9/10.

``check`` compares by cross multiplication; n is the 17."""
PARAMS = {'n': 17}
ANSWER = ((17, 20), (7, 8), (9, 10))
VARIANTS = [{'n': 19}]


def solve(n=17):
    return tuple(sorted(((7, 8), (9, 10), (n, 20)), key=lambda f: f[0] * 40 // f[1]))


def check(n=17):
    f = ((7, 8), (9, 10), (n, 20))
    place = {a: sum(b[0] * a[1] < a[0] * b[1] for b in f) for a in f}
    return tuple(sorted(f, key=place.get))

