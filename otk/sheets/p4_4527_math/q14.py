"""ข้อ 14 — 23,567 + 56,000 − 36,900 = 42,667 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 23567, 'steps': [('+', 56000), ('-', 36900)]}
ANSWER = 42667
VARIANTS = [{'start': 25000}, {'steps': [('+', 56000), ('-', 40000)]}, {'start': 1200, 'steps': [('+', 3400), ('-', 2550)]}]


def solve(start=23567, steps=[('+', 56000), ('-', 36900)]):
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


def check(start=23567, steps=[('+', 56000), ('-', 36900)]):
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
