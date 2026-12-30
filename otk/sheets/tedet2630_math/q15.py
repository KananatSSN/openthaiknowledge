"""ข้อ 15 — The third solid has 12 cubes, the others 14. The answer is the option number.

``check`` counts the cubes layer by layer; o lists the heights."""
PARAMS = {'o': (((2, 2, 2), (2, 2, 2), (1, 1, 0)), ((3, 3, 3), (1, 1, 3)), ((3, 3, 2), (2, 1, 1)), ((2, 3, 3, 2), (2, 1, 1, 0)), ((2, 2, 3, 1), (2, 1, 1, 1), (0, 1, 0, 0)))}
ANSWER = 3
VARIANTS = [{'o': (((2, 2, 2), (2, 2, 2), (1, 1, 0)), ((3, 3, 2), (2, 1, 1)), ((3, 3, 3), (1, 1, 3)), ((2, 3, 3, 2), (2, 1, 1, 0)), ((2, 2, 3, 1), (2, 1, 1, 1), (0, 1, 0, 0)))}]


def solve(o=(((2, 2, 2), (2, 2, 2), (1, 1, 0)), ((3, 3, 3), (1, 1, 3)), ((3, 3, 2), (2, 1, 1)), ((2, 3, 3, 2), (2, 1, 1, 0)), ((2, 2, 3, 1), (2, 1, 1, 1), (0, 1, 0, 0)))):
    v = [sum(map(sum, s)) // 2 for s in o]
    return next(k for k, a in enumerate(v, 1) if v.count(a) == 1)


def check(o=(((2, 2, 2), (2, 2, 2), (1, 1, 0)), ((3, 3, 3), (1, 1, 3)), ((3, 3, 2), (2, 1, 1)), ((2, 3, 3, 2), (2, 1, 1, 0)), ((2, 2, 3, 1), (2, 1, 1, 1), (0, 1, 0, 0)))):
    v = [sum(h > z for r in s for h in r for z in range(3)) for s in o]
    usual = sorted(v)[2]
    out = [k for k, a in enumerate(v, 1) if a != usual]
    return out[0] if len(out) == 1 and all(a % 2 == 0 for a in v) else None

