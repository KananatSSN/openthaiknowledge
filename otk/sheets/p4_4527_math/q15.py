"""ข้อ 15 — 32,500 − 22,900 + 45,397 = 54,997 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 32500, 'steps': [('-', 22900), ('+', 45397)]}
ANSWER = 54997
VARIANTS = [{'start': 35000}, {'steps': [('-', 22900), ('+', 40000)]}, {'start': 8000, 'steps': [('-', 5250), ('+', 1999)]}]


def solve(start=32500, steps=[('-', 22900), ('+', 45397)]):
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


def check(start=32500, steps=[('-', 22900), ('+', 45397)]):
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
