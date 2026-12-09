"""ข้อ 6 — the sight line rises 9/16 per unit, so over 16 m it rises 9 m; with the eye at 1.70 m the pole is 10.7 m.

The answer is the pole's height in metres. ``check`` follows the sight line through the ruler's top to the pole."""

PARAMS = {'eye': 170, 'arm': 80, 'ruler': 45, 'dist': 1600}
ANSWER = 10.7
VARIANTS = [{'dist': 800}, {'eye': 150}, {'arm': 60, 'ruler': 30, 'dist': 1200}]
TOL = 1e-9


def solve(eye=170, arm=80, ruler=45, dist=1600):
    return (eye + dist * ruler / arm) / 100


def check(eye=170, arm=80, ruler=45, dist=1600):
    P = (0.0, float(eye))
    Q = (float(arm), float(eye + ruler))
    t = dist / Q[0]
    return (P[1] + (Q[1] - P[1]) * t) / 100
