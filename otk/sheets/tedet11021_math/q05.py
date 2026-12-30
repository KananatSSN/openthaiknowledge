"""ข้อ 5 — Jackson 241, Lucas 240. The answer is the option number.

``check`` counts the better ones; o lists the weights."""
PARAMS = {'o': [(103, 135), (107, 132), (108, 133), (105, 131), (106, 134)]}
ANSWER = 5
VARIANTS = [{'o': [(107, 132), (108, 133), (105, 131), (106, 134), (103, 135)]}]


def solve(o=[(103, 135), (107, 132), (108, 133), (105, 131), (106, 134)]):
    s = [a + b for a, b in o]
    return s.index(sorted(s)[-2]) + 1


def check(o=[(103, 135), (107, 132), (108, 133), (105, 131), (106, 134)]):
    return next(k for k, (a, b) in enumerate(o, 1) if sum(c - a > b - d for c, d in o) == 1)

