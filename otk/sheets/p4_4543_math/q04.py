"""ข้อ 4 — of the options only 21,532,206 > 21,512,208 (option 1).

The answer is the 1-based option greater than the bound. ``check`` compares digit strings of equal length."""

PARAMS = {'bound': 21512208, 'opts': [21532206, 21509219, 21507362, 21505452]}
ANSWER = 1
VARIANTS = [{'bound': 21530000, 'opts': [21529206, 21509219, 21537362, 21505452]}, {'bound': 21506000, 'opts': [21505206, 21504219, 21507362, 21505452]}, {'opts': [21512206, 21509219, 21507362, 21605452]}]


def solve(bound=21512208, opts=[21532206, 21509219, 21507362, 21505452]):
    ok = [i + 1 for i, x in enumerate(opts) if x > bound]
    return ok[0] if len(ok) == 1 else None


def check(bound=21512208, opts=[21532206, 21509219, 21507362, 21505452]):
    w = len(str(max(opts + [bound])))
    b = str(bound).zfill(w)
    ok = [i + 1 for i, x in enumerate(opts) if str(x).zfill(w) > b]
    return ok[0] if len(ok) == 1 else None
