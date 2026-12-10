"""ข้อ 21 — f′(x) = 3(x + 1)(x − 2): positive, negative, positive, so f has a relative maximum at −1 (ก true)
and a relative minimum at 2 (ข true), decreases on (−1, 2) (ค false) and increases on (−∞, −1) (ง false): 2.

The answer is how many of ก–ง (fixed at −1 and 2) hold when f(x) = lead·x³ + … has critical points p < q.
``check`` builds f from Vieta and tests each statement on sampled values of f."""

PARAMS = {'p': -1, 'q': 2, 'lead': 1}
ANSWER = 2
VARIANTS = [{'lead': -1}, {'p': 2, 'q': 5}, {'p': -3, 'q': -1, 'lead': -2}]


def solve(p=-1, q=2, lead=1):
    up_outside = lead > 0                         # f′ = 3·lead·(x − p)(x − q)
    def kind(x):
        if x not in (p, q):
            return None
        return 'max' if (x == p) == up_outside else 'min'
    def slope_sign(x):
        s = 1 if (x - p) * (x - q) > 0 else -1
        return s if up_outside else -s
    rising_mid = all(slope_sign(x) > 0 for x in (-0.999, 0.5, 1.999))
    falling_left = all(slope_sign(x) < 0 for x in (-50, -10, -1.001))
    return sum((kind(-1) == 'max', kind(2) == 'min', rising_mid, falling_left))


def check(p=-1, q=2, lead=1):
    a, b = -1.5 * lead * (p + q), 3 * lead * p * q          # f′ = 3·lead·x² + 2a x + b
    f = lambda x: lead * x ** 3 + a * x ** 2 + b * x
    h = 1e-3
    is_max = lambda x: f(x - h) < f(x) > f(x + h)
    is_min = lambda x: f(x - h) > f(x) < f(x + h)
    xs = lambda lo, hi: [lo + (hi - lo) * i / 400 for i in range(401)]
    inc = lambda pts: all(f(u) < f(v) for u, v in zip(pts, pts[1:]))
    dec = lambda pts: all(f(u) > f(v) for u, v in zip(pts, pts[1:]))
    return sum((is_max(-1), is_min(2), inc(xs(-1, 2)), dec(xs(-60, -1))))
