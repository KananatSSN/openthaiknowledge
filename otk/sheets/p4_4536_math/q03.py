"""ข้อ 3 — 309,500 − 110,600 = 198,900 more pairs (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 309500, 'steps': [('-', 110600)]}
ANSWER = 198900
VARIANTS = [{'start': 400000}, {'steps': [('-', 125750)]}, {'start': 5600, 'steps': [('-', 2345)]}]


def solve(start=309500, steps=[('-', 110600)]):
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


def check(start=309500, steps=[('-', 110600)]):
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
