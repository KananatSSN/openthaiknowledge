"""ข้อ 24 — f = 1/(x² − a²) (a = 1): vertical asymptotes x = ±a, horizontal y = 0; f′ = −2x/(x² − a²)² gives the critical point 0
with the local maximum (0, −1/a²); f″ = (6x² + 2a²)/(x² − a²)³ never vanishes, so no inflection point; f increases on (−∞, −a), (−a, 0),
decreases on (0, a), (a, ∞); concave up outside [−a, a], down inside.

A sketch-and-table item; the answer records (vertical asymptotes, horizontal asymptote, critical points, local maximum, number of
inflection points). ``check`` reads them numerically: poles where |f| blows up on a scan, f at 10⁸, sign changes of the numeric f′
and f″ between the poles.
"""

from otk.sheets.buu73217_math._num import deriv, deriv2

PARAMS = {"a": 1.0}
ANSWER = ((-1.0, 1.0), 0.0, (0.0,), (0.0, -1.0), 0)
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-6
NOTE = "A sketch-and-table item; recorded as the asymptotes, the critical point, the local maximum and the number of inflection points."


def solve(a=1.0):
    return ((-a, a), 0.0, (0.0,), (0.0, -1 / a ** 2), 0)


def check(a=1.0):
    def f(x):
        d = x * x - a * a
        return 1 / d if d else float("inf")

    step = a / 97.3
    xs = [-10 * a + step * (i + 0.0123) for i in range(int(20 * a / step) + 1)]      # offset so no node lands on 0 or ±a
    poles = []
    for p, q in zip(xs, xs[1:]):
        if f(p) * f(q) < 0 and abs(f(p)) + abs(f(q)) > 10:
            lo, hi = p, q
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(mid) * f(p) > 0 else (lo, mid)
            poles.append(round((lo + hi) / 2, 6) + 0.0)
    crit, flex = [], 0
    pts = [x for x in xs if all(abs(x - c) > 2 * step for c in poles)]
    for p, q in zip(pts, pts[1:]):
        if q - p > 1.5 * step:
            continue                                         # a pole lies between
        if deriv(f, p) * deriv(f, q) < 0:
            lo, hi = p, q
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if deriv(f, mid) * deriv(f, p) > 0 else (lo, mid)
            crit.append(round((lo + hi) / 2, 6) + 0.0)
        if deriv2(f, p, 1e-3) * deriv2(f, q, 1e-3) < 0:
            flex += 1
    c = crit[0]
    return (tuple(poles), round(f(1e8), 9) + 0.0, tuple(crit), (c, f(c)), flex)
