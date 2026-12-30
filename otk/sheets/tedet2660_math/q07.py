"""ข้อ 7 — The one with the fewest steps. The answer is the option number.

``check`` compares the lengths of the steps; o lists the numbers of steps."""
PARAMS = {'o': (47, 54, 39, 51, 57)}
ANSWER = 3
VARIANTS = [{'o': (47, 54, 59, 51, 57)}]


def solve(o=(47, 54, 39, 51, 57)):
    return o.index(min(o)) + 1


def check(o=(47, 54, 39, 51, 57)):
    field = 1
    for v in o:
        field *= v
    step = [field // v for v in o]
    return step.index(max(step)) + 1

