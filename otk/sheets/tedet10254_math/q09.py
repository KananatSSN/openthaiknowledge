"""ข้อ 9 — Bangladesh comes after India. The answer is the option number.

``check`` counts the larger ones; o lists the numbers."""
PARAMS = {'o': [68260012, 164349344, 94756697, 143391110, 1338591691]}
ANSWER = 2
VARIANTS = [{'o': [164349344, 94756697, 143391110, 1338591691, 68260012]}]


def solve(o=[68260012, 164349344, 94756697, 143391110, 1338591691]):
    return o.index(sorted(o)[-2]) + 1


def check(o=[68260012, 164349344, 94756697, 143391110, 1338591691]):
    return next(k for k, x in enumerate(o, 1) if sum(y > x for y in o) == 1)

