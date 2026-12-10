"""ข้อ 9 — ที่ดิน 3 แปลงเท่ากันวางเรียงกัน รั้วยาว P = 240 m: with the field's depth h (4 fence segments) and length L (2 segments),
4h + 2L = P; the area L h = (P/2 − 2h)h is largest at h = P/8 = 30, L = P/4 = 60, so each plot is L/3 = 20 m by h = 30 m.

The answer is ((plot width, plot length), (field length, field depth)) = ((20, 30), (60, 30)). ``check`` maximizes the area by
golden-section search.
"""

import math

PARAMS = {"p": 240.0, "plots": 3}
ANSWER = ((20.0, 30.0), (60.0, 30.0))
VARIANTS = [{"p": 120.0}, {"plots": 2}, {"p": 400.0, "plots": 4}]
TOL = 1e-6
NOTE = "The transcriber's worked answer (30 m by 60 m) is the whole field; the question asks for each plot, which is 20 m by 30 m."


def solve(p=240.0, plots=3):
    h = p / (2 * (plots + 1))       # (plots + 1)h + 2L = p, area L h = h(p − (plots + 1)h)/2
    L = (p - (plots + 1) * h) / 2
    return ((L / plots, h), (L, h))


def check(p=240.0, plots=3):
    def area(h):
        return h * (p - (plots + 1) * h) / 2

    lo, hi = 0.0, p / (plots + 1)
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if area(m1) > area(m2) else (m1, hi)
    h = (lo + hi) / 2
    L = (p - (plots + 1) * h) / 2
    return ((L / plots, h), (L, h))
