"""ข้อ 15 — (1,200 ÷ 400) + 5 = 8 kg (option 1). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1200, 'steps': [('/', 400), ('+', 5)]}
ANSWER = 8
VARIANTS = [{'start': 2000}, {'steps': [('/', 300), ('+', 5)]}, {'start': 900, 'steps': [('/', 150), ('+', 2)]}]


def solve(start=1200, steps=[('/', 400), ('+', 5)]):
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


def check(start=1200, steps=[('/', 400), ('+', 5)]):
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
