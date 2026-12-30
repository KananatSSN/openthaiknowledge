"""ข้อ 19 — Three apples are two mangoes, six peaches and twelve cherries.

``check`` tries weights; c is the 4 cherries."""
PARAMS = {'c': 4}
ANSWER = 12
VARIANTS = [{'c': 6}]


def solve(c=4):
    return 2 * 3 * c // 2


def check(c=4):
    # a cherry weighs 6
    peach = next(v for v in range(1, 200) if 2 * v == c * 6)
    mango = 3 * peach
    apple = next(v for v in range(1, 500) if 3 * v == 2 * mango)
    return 3 * apple // 6

