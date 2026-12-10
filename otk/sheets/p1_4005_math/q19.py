"""ข้อ 19 — needed less had: 65 − 23 = 42 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 65, 'steps': [('-', 23)]}
ANSWER = 42
VARIANTS = [{'start': 67}, {'steps': [('-', 24)]}, {'start': 70, 'steps': [('-', 25)]}]


def solve(start=65, steps=[('-', 23)]):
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


def check(start=65, steps=[('-', 23)]):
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
