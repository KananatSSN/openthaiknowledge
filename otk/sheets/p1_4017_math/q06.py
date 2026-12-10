"""ข้อ 6 — fried-egg rice is 45 baht cheaper: 35 + 45 = 80 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 35, 'steps': [('+', 45)]}
ANSWER = 80
VARIANTS = [{'start': 37}, {'steps': [('+', 46)]}, {'start': 40, 'steps': [('+', 47)]}]


def solve(start=35, steps=[('+', 45)]):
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


def check(start=35, steps=[('+', 45)]):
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
