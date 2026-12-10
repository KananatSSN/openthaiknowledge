"""ข้อ 4 — of the options only 898,708 < 978,555 (option 2).

The answer is the 1-based option less than the bound. ``check`` compares digit strings of equal length."""

PARAMS = {'bound': 978555, 'opts': [978585, 898708, 979655, 995876]}
ANSWER = 2
VARIANTS = [{'bound': 899000}, {'opts': [978585, 999708, 979655, 975876]}, {'bound': 900000, 'opts': [978585, 899999, 979655, 995876]}]


def solve(bound=978555, opts=[978585, 898708, 979655, 995876]):
    ok = [i + 1 for i, x in enumerate(opts) if x < bound]
    return ok[0] if len(ok) == 1 else None


def check(bound=978555, opts=[978585, 898708, 979655, 995876]):
    w = len(str(max(opts + [bound])))
    b = str(bound).zfill(w)
    ok = [i + 1 for i, x in enumerate(opts) if str(x).zfill(w) < b]
    return ok[0] if len(ok) == 1 else None
