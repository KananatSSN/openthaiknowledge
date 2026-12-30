"""ข้อ 17 — The van drives 1.2 km in the last 2 of its 20 minutes: 36 km an hour; 12t = 36(t − 38).

``check`` moves both along the road; w is the 38 minutes."""
from fractions import Fraction

PARAMS = {'w': 38}
ANSWER = 57
VARIANTS = [{'w': 37}]


def solve(w=38):
    # the van arrives after w - 30 minutes; it needs w - 36 minutes for the way that takes the bicycle 6 minutes
    r = Fraction(6, w - 36)
    return r * w / (r - 1)


def check(w=38):
    bike = 12
    way = Fraction(bike * 6, 60)
    van = way / (w - 30 - 6)                 # km a minute
    t = w * 100
    while Fraction(bike * t, 6000) > van * Fraction(t - 100 * w, 100):
        t += 1
    return t / 100 if Fraction(t, 6000) * bike < 20 * van else None

