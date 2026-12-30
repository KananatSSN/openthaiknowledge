"""ข้อ 6 — 135 and 205 minutes: 70 minutes longer. The answer is the option number.

``check`` tests the statements; f is the arrival of สายฟ้า in minutes."""
PARAMS = {'f': 775}
ANSWER = 2
VARIANTS = [{'f': 635}]


def solve(f=775):
    return 2 if f > 705 else 1


def check(f=775):
    rain, bolt = 11 * 60 + 45 - 570, f - 570
    ok = (rain - bolt == 70, bolt - rain == 70, bolt + rain == 330, bolt + rain == 630)
    return next(k for k, w in enumerate(ok, 1) if w)

