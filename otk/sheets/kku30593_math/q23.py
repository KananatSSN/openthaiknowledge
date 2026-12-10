"""ข้อ 23 — 1 mango, 2 bananas, 2 guavas to 5 pupils: 5!/(2!·2!) = 30.

The answer is the count. ``check`` lists the distinct arrangements."""

PARAMS = {'fruit': (1, 2, 2)}
ANSWER = 30
VARIANTS = [{'fruit': (1, 1, 3)}, {'fruit': (2, 2, 2)}, {'fruit': (3, 2, 0)}]


def solve(fruit=(1, 2, 2)):
    import math
    v = math.factorial(sum(fruit))
    for k in fruit:
        v //= math.factorial(k)
    return v


def check(fruit=(1, 2, 2)):
    from itertools import permutations
    items = [i for i, k in enumerate(fruit) for _ in range(k)]
    return len(set(permutations(items)))
