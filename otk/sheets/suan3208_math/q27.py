"""ข้อ 27 — teenagers (44) read more than children (40); women (37) read more than the average (36); municipal residents (40)
more than non-municipal (31); the south (37) is above the average: only statement 4 holds.

The answer is the true statement. Bar values are read from the chart as the transcript gives them (in minutes). ``check`` ranks the
age bars."""

PARAMS = {'bars': {'all': 36, 'male': 35, 'female': 37, 'child': 40, 'teen': 44, 'work': 31, 'old': 32, 'muni': 40, 'nonmuni': 31, 'south': 37}}
ANSWER = 4
VARIANTS = [{'bars': {'all': 36, 'male': 35, 'female': 37, 'child': 46, 'teen': 44, 'work': 31, 'old': 32, 'muni': 40, 'nonmuni': 31, 'south': 37}}, {'bars': {'all': 36, 'male': 35, 'female': 35, 'child': 40, 'teen': 44, 'work': 31, 'old': 32, 'muni': 40, 'nonmuni': 31, 'south': 35}}, {'bars': {'all': 36, 'male': 35, 'female': 37, 'child': 40, 'teen': 44, 'work': 31, 'old': 32, 'muni': 30, 'nonmuni': 31, 'south': 37}}]
NOTE = "The chart's labels are hard to read; values follow the transcript."


def solve(bars={'all': 36, 'male': 35, 'female': 37, 'child': 40, 'teen': 44, 'work': 31, 'old': 32, 'muni': 40, 'nonmuni': 31, 'south': 37}):
    b = bars
    sts = [b["child"] > max(b["teen"], b["work"], b["old"]), b["female"] < b["all"], b["muni"] < b["nonmuni"], b["south"] > b["all"]]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(bars={'all': 36, 'male': 35, 'female': 37, 'child': 40, 'teen': 44, 'work': 31, 'old': 32, 'muni': 40, 'nonmuni': 31, 'south': 37}):
    b = bars
    ages = sorted(("child", "teen", "work", "old"), key=lambda k: -b[k])
    sts = [ages[0] == "child" and b[ages[0]] != b[ages[1]], b["all"] - b["female"] > 0, b["nonmuni"] - b["muni"] > 0, b["all"] - b["south"] < 0]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
