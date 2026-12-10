"""ข้อ 1 — a filled dot at −4 with the ray to the right shows x ≥ −4 (option 1).

The answer is (op, bound) for the graph's dot (filled or open), value and direction. ``check`` samples the graph."""

PARAMS = {'filled': True, 'at': -4, 'right': True}
ANSWER = (">=", -4)
VARIANTS = [{'filled': False}, {'right': False}, {'at': 3, 'filled': False, 'right': False}]


def solve(filled=True, at=-4, right=True):
    op = (">" if right else "<") + ("=" if filled else "")
    return (op, at)


def check(filled=True, at=-4, right=True):
    ins = lambda x: (x >= at if filled else x > at) if right else (x <= at if filled else x < at)
    ops = {"<": lambda x, b: x < b, "<=": lambda x, b: x <= b, ">": lambda x, b: x > b, ">=": lambda x, b: x >= b}
    for op in ops:
        if all(ops[op](at + d / 4, at) == ins(at + d / 4) for d in range(-40, 41)):
            return (op, at)
    return None
