"""ข้อ 6 — The true value lies within 20 ml: 5.34 to 5.38. The answer is the option number.

``check`` rounds each value to the scale; o lists the options in ml."""
PARAMS = {'o': (5341, 5347, 5373, 5374, 5381)}
ANSWER = 5
VARIANTS = [{'o': (5341, 5337, 5373, 5374, 5379)}]


def solve(o=(5341, 5347, 5373, 5374, 5381)):
    return next(k for k, v in enumerate(o, 1) if not 5340 <= v < 5380)


def check(o=(5341, 5347, 5373, 5374, 5381)):
    bad = [k for k, v in enumerate(o, 1) if min(range(0, 8001, 40), key=lambda m: abs(m - v)) != 5360]
    return bad[0] if len(bad) == 1 else None

