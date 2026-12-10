"""ข้อ 15 — 18,653 − 3,570 + 2,200 = 17,283 books (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 18653, 'steps': [('-', 3570), ('+', 2200)]}
ANSWER = 17283
VARIANTS = [{'start': 20000}, {'steps': [('-', 4000), ('+', 2200)]}, {'start': 999, 'steps': [('-', 333), ('+', 111)]}]


def solve(start=18653, steps=[('-', 3570), ('+', 2200)]):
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


def check(start=18653, steps=[('-', 3570), ('+', 2200)]):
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
