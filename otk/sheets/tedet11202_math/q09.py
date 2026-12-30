"""ข้อ 9 — The strip has parallel edges, so the angles at the top are 40° and 70°.

``check`` uses the small triangle; a is the 40° and b the 70°."""
PARAMS = {'a': 40, 'b': 70}
ANSWER = 70
VARIANTS = [{'a': 50, 'b': 70}]


def solve(a=40, b=70):
    return 180 - (a + b)


def check(a=40, b=70):
    # the third angle of the small triangle equals b: parallel edges cut by the middle strip
    return next(x for x in range(1, 180) if a + b + x == 180)

