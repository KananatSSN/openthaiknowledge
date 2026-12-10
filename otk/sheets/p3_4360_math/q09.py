"""ข้อ 9 — 65,400 − 54,785 = 10,615 chickens (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 65400, 'steps': [('-', 54785)]}
ANSWER = 10615
VARIANTS = [{'start': 70000}, {'steps': [('-', 61234)]}, {'start': 800, 'steps': [('-', 345)]}]


def solve(start=65400, steps=[('-', 54785)]):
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


def check(start=65400, steps=[('-', 54785)]):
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
