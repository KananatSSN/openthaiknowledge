"""ข้อ 9 — 723,200 − 682,000 = 41,200 baht left (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 723200, 'steps': [('-', 682000)]}
ANSWER = 41200
VARIANTS = [{'start': 800000}, {'steps': [('-', 699999)]}, {'start': 65000, 'steps': [('-', 12345)]}]


def solve(start=723200, steps=[('-', 682000)]):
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


def check(start=723200, steps=[('-', 682000)]):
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
