"""ข้อ 4 — 600,000 − 482,610 − 25,500 = 91,890 reams (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 600000, 'steps': [('-', 482610), ('-', 25500)]}
ANSWER = 91890
VARIANTS = [{'start': 650000}, {'steps': [('-', 482610), ('-', 31250)]}, {'start': 80000, 'steps': [('-', 45678), ('-', 1234)]}]


def solve(start=600000, steps=[('-', 482610), ('-', 25500)]):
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


def check(start=600000, steps=[('-', 482610), ('-', 25500)]):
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
