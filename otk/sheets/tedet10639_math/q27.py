"""ข้อ 27 — 60 + 180 = 5.5t gives t = 43 7/11. The answer is the option number.

``check`` tests the angle at each time; o lists the minutes as fractions of 143."""
from fractions import Fraction

PARAMS = {'o': ((43, 0), (43, 91), (43, 110), (43, 130), (44, 0))}
ANSWER = 2
VARIANTS = [{'o': ((43, 91), (43, 0), (43, 110), (43, 130), (44, 0))}]


def solve(o=((43, 0), (43, 91), (43, 110), (43, 130), (44, 0))):
    t = Fraction(480, 11)
    return o.index((int(t), (t - int(t)) * 143)) + 1


def check(o=((43, 0), (43, 91), (43, 110), (43, 130), (44, 0))):
    ok = []
    for k, (m, part) in enumerate(o, 1):
        t = m + Fraction(part, 143)
        if (6 * t - 60 - t / 2) % 360 == 180:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

