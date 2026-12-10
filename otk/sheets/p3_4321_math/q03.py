"""ข้อ 3 — 225, 275, 325, 375 goes up by 50 (option 1).

The answer is the 1-based option that goes up by 50 each time. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[225, 275, 325, 375], [412, 432, 452, 472], [185, 183, 186, 189], [219, 319, 419, 519]]}
ANSWER = 1
VARIANTS = [{'opts': [[412, 432, 452, 472], [225, 275, 325, 375], [185, 183, 186, 189], [219, 319, 419, 519]]}, {'opts': [[225, 265, 305, 345], [412, 462, 512, 562], [185, 183, 186, 189], [219, 319, 419, 519]]}, {'opts': [[225, 275, 325, 385], [412, 432, 452, 472], [185, 183, 186, 189], [519, 569, 619, 669]]}]


def solve(opts=[[225, 275, 325, 375], [412, 432, 452, 472], [185, 183, 186, 189], [219, 319, 419, 519]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j + 1] - s[j] == 50 for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[225, 275, 325, 375], [412, 432, 452, 472], [185, 183, 186, 189], [219, 319, 419, 519]]):
    ok = []
    for i, s in enumerate(opts):
        if s == [s[0] + 50 * j for j in range(len(s))]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
