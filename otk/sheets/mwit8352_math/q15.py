"""ข้อ 15 — a triangle of base 20 and height 2h has the area of a trapezoid of height h: 20h = (a + b)h/2, so a + b = 40, and with legs summing
to 16 the perimeter is 56.

The answer is the perimeter. ``check`` sets h = 1 and solves the area equation by bisection.
"""

PARAMS = {"T": 20.0, "legs": 16.0, "m": 2.0}
ANSWER = 56.0
VARIANTS = [{"T": 12.0}, {"legs": 10.0}, {"m": 3.0}]
TOL = 1e-9
NOTE = "The recollector is unsure of the numbers; read as recalled."


def solve(T=20.0, legs=16.0, m=2.0):
    return m * T + legs


def check(T=20.0, legs=16.0, m=2.0):
    h = 1.0
    lo, hi = 0.0, 1e4
    for _ in range(200):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if s * h / 2 < T * m * h / 2 else (lo, s)
    return (lo + hi) / 2 + legs
