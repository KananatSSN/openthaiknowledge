"""ข้อ 3 — 11/12 < 26/12 < 28/12: white, black, red.

``check`` compares by cross multiplication; r is the 7 of the red rope."""
PARAMS = {'r': 7}
ANSWER = ('ขาว', 'ดำ', 'แดง')
VARIANTS = [{'r': 5}]


def solve(r=7):
    t = {'แดง': 4 * r, 'ขาว': 11, 'ดำ': 26}
    return tuple(sorted(t, key=t.get))


def check(r=7):
    v = {'แดง': (r, 3), 'ขาว': (11, 12), 'ดำ': (13, 6)}
    place = {a: sum(y[0] * x[1] < x[0] * y[1] for y in v.values()) for a, x in v.items()}
    return tuple(sorted(v, key=place.get))

