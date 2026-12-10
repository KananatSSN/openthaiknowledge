"""ข้อ 6 — the bonus is 111,350 − 52,680 = 58,670 baht (option 1). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 111350, 'steps': [('-', 52680)]}
ANSWER = 58670
VARIANTS = [{'start': 120000}, {'steps': [('-', 49990)]}, {'start': 30500, 'steps': [('-', 17250)]}]


def solve(start=111350, steps=[('-', 52680)]):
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


def check(start=111350, steps=[('-', 52680)]):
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
