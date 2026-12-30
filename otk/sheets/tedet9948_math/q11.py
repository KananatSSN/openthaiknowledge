"""ข้อ 11 — 72π + 54π + 96. The answer is the option number.

``check`` adds the faces and compares; o lists the options as (part with π, whole part)."""
from math import pi

PARAMS = {'o': ((96, 126), (102, 126), (126, 48), (126, 96), (132, 96))}
ANSWER = 4
VARIANTS = [{'o': ((126, 96), (102, 126), (126, 48), (96, 126), (132, 96))}]


def solve(o=((96, 126), (102, 126), (126, 48), (126, 96), (132, 96))):
    return o.index((2 * 6 * 8 * 3 // 4 + 2 * 36 * 3 // 4, 2 * 6 * 8)) + 1


def check(o=((96, 126), (102, 126), (126, 48), (126, 96), (132, 96))):
    arc = 1.5 * pi * 6
    sector = arc * 6 / 2
    total = arc * 8 + 2 * sector + 6 * 8 + 6 * 8
    ok = [k for k, (p, c) in enumerate(o, 1) if abs(p * pi + c - total) < 1e-9]
    return ok[0] if len(ok) == 1 else None

