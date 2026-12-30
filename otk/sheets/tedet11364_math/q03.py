"""ข้อ 3 — 100 − 37.2 − 17.9 − 7.7 − 7.4 − 3.3 − 1.3 = 25.2. The answer is the option number.

``check`` works in tenths of a percent; o lists the options in tenths."""
PARAMS = {'o': (198, 208, 232, 252, 256)}
ANSWER = 4
VARIANTS = [{'o': (252, 208, 232, 198, 256)}]


def solve(o=(198, 208, 232, 252, 256)):
    japan = 1000 - 372 - (372 - 193) - 77 - 74 - 33 - 13
    return o.index(japan) + 1


def check(o=(198, 208, 232, 252, 256)):
    ok = [k for k, v in enumerate(o, 1) if v + 372 + 77 + 74 + 33 + 13 + 372 - 193 == 1000]
    return ok[0] if len(ok) == 1 else None

