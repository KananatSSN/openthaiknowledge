"""ข้อ 26 — The two heights are 171 ± 6, that is 165 and 177: option 177.

The answer lists the options that are one of the heights. ``check`` tries whole heights for the shorter one."""
PARAMS = {'spread': 12, 'mean': 171, 'options': (167, 172, 175, 177)}
ANSWER = '177'
VARIANTS = [{'spread': 8}, {'mean': 169, 'spread': 6}]


def solve(spread=12, mean=171, options=(167, 172, 175, 177)):
    pair = (mean - spread // 2, mean + spread // 2)
    return ', '.join(str(v) for v in options if v in pair) or 'ไม่มี'


def check(spread=12, mean=171, options=(167, 172, 175, 177)):
    low = next(h for h in range(100, 250) if h + (h + spread) == 2 * mean)
    return ', '.join(str(v) for v in options if v in (low, low + spread)) or 'ไม่มี'
