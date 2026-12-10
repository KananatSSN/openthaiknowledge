"""ข้อ 19 — 50 − 18 = 32 litres more (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 50, 'steps': [('-', 18)]}
ANSWER = 32
VARIANTS = [{'start': 60}, {'steps': [('-', 19)]}, {'start': 25, 'steps': [('-', 9)]}]


def solve(start=50, steps=[('-', 18)]):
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


def check(start=50, steps=[('-', 18)]):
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
