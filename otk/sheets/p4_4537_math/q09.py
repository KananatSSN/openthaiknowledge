"""ข้อ 9 — 275 × 85 = 23,375 passengers (option 2). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 275, 'steps': [('*', 85)]}
ANSWER = 23375
VARIANTS = [{'start': 250}, {'steps': [('*', 60)]}, {'start': 48, 'steps': [('*', 35)]}]


def solve(start=275, steps=[('*', 85)]):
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


def check(start=275, steps=[('*', 85)]):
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
