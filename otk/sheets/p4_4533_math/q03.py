"""ข้อ 3 — 1,599,999 − 783,950 − 534,760 = 281,289 baht more (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1599999, 'steps': [('-', 783950), ('-', 534760)]}
ANSWER = 281289
VARIANTS = [{'start': 1750000}, {'steps': [('-', 800000), ('-', 534760)]}, {'start': 990000, 'steps': [('-', 250500), ('-', 312345)]}]


def solve(start=1599999, steps=[('-', 783950), ('-', 534760)]):
    v = start
    for op, x in steps:
        if op == "+":
            v += x
        elif op == "-":
            v -= x
        elif op == "*":
            v *= x
        else:
            q, r = divmod(v, x)
            if r:
                return None
            v = q
    return v


def check(start=1599999, steps=[('-', 783950), ('-', 534760)]):
    v = start
    for op, x in steps:
        if op in "+-":
            v = v + x if op == "+" else v - x
        elif op == "*":
            t = 0
            for _ in range(x):
                t += v
            v = t
        else:
            q = 0
            while v >= x:
                v -= x
                q += 1
            if v:
                return None
            v = q
    return v
