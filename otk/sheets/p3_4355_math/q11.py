"""ข้อ 11 — 36,595 − 1,200 = 35,395 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 36595, 'steps': [('-', 1200)]}
ANSWER = 35395
VARIANTS = [{'start': 40000}, {'steps': [('-', 2500)]}, {'start': 999, 'steps': [('-', 99)]}]


def solve(start=36595, steps=[('-', 1200)]):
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


def check(start=36595, steps=[('-', 1200)]):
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
