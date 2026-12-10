"""ข้อ 15 — in 326.74 the 4 is in the hundredths place (option 2).

The answer is the 1-based option that has the digit 4 in the hundredths place (the options are digit strings). ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': ['276.40', '326.74', '495.562', '753.184']}
ANSWER = 2
VARIANTS = [{'opts': ['326.74', '495.562', '753.184', '276.40']}, {'opts': ['276.04', '326.47', '495.562', '753.184']}, {'opts': ['276.40', '326.7', '495.542', '753.184']}]


def solve(opts=['276.40', '326.74', '495.562', '753.184']):
    ok = [i + 1 for i, o in enumerate(opts) if len(o.split('.')[1]) >= 2 and o.split('.')[1][1] == '4']
    return ok[0] if len(ok) == 1 else None


def check(opts=['276.40', '326.74', '495.562', '753.184']):
    ok = []
    for i, o in enumerate(opts):
        if int(round(float(o) * 100)) % 10 == 4:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
