"""ข้อ 19 — (19,600 − 10,000) ÷ 12 = 800 baht a month (option 4). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 19600, 'steps': [('-', 10000), ('/', 12)]}
ANSWER = 800
VARIANTS = [{'start': 22000}, {'steps': [('-', 4000), ('/', 12)]}, {'start': 9000, 'steps': [('-', 1500), ('/', 10)]}]


def solve(start=19600, steps=[('-', 10000), ('/', 12)]):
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


def check(start=19600, steps=[('-', 10000), ('/', 12)]):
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
