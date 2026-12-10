"""ข้อ 16 — 60 − 25 = 35 oranges among 5 friends is 7 each (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 60, 'steps': [('-', 25), ('/', 5)]}
ANSWER = 7
VARIANTS = [{'start': 70}, {'steps': [('-', 25), ('/', 7)]}, {'start': 50, 'steps': [('-', 14), ('/', 4)]}]


def solve(start=60, steps=[('-', 25), ('/', 5)]):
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


def check(start=60, steps=[('-', 25), ('/', 5)]):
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
