"""ข้อ 11 — 125 − (32 + 12) = 81 cartons (option 4). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 125, 'steps': [('-', 32), ('-', 12)]}
ANSWER = 81
VARIANTS = [{'start': 140}, {'steps': [('-', 40), ('-', 12)]}, {'start': 60, 'steps': [('-', 15), ('-', 9)]}]


def solve(start=125, steps=[('-', 32), ('-', 12)]):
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


def check(start=125, steps=[('-', 32), ('-', 12)]):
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
