"""ข้อ 4 — In 1 to 3 the premise holds and the conclusion fails; 4 ends in P → P.

``check`` evaluates them on a stretch of the integers."""
PARAMS = {'low': -9}                            # the universe starts here
ANSWER = '4'
VARIANTS = [{'low': 1}]


def solve(low=-9):
    return '4' if low <= 0 else '1, 2, 3, 4'


def check(low=-9):
    U = range(low, 10)

    def imp(a, b):
        return not a or b
    every, some = all(x > 0 for x in U), any(x > 0 for x in U)
    t = (imp(all(x > 0 or x <= 0 for x in U), every or all(x <= 0 for x in U)),
         imp(some and any(x <= 0 for x in U), any(x > 0 and x <= 0 for x in U)),
         imp(all(imp(x > 0, x > 0) for x in U), imp(some, every)), imp(all(imp(x > 0, x > 0) for x in U), imp(every, every)))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
