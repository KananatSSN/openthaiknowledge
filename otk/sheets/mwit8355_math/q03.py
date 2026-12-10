"""ข้อ 3 — green : red = 4 : 3; after taking 5 of each it is 3 : 2: (4k − 5)·2 = (3k − 5)·3 gives k = 5, so there were 15 red.

The answer is the red count at first. ``check`` tries every k.
"""

PARAMS = {"r1": (4, 3), "take": 5, "r2": (3, 2)}
ANSWER = 15
VARIANTS = [{"take": 10}, {"r2": (5, 3)}, {"r1": (5, 4), "take": 3}]


def solve(r1=(4, 3), take=5, r2=(3, 2)):
    # (g·k − t)·r2[1] = (r·k − t)·r2[0]
    num = take * (r2[1] - r2[0])
    den = r1[0] * r2[1] - r1[1] * r2[0]
    return r1[1] * num // den if num % den == 0 else None


def check(r1=(4, 3), take=5, r2=(3, 2)):
    for k in range(1, 10000):
        g, r = r1[0] * k - take, r1[1] * k - take
        if g > 0 and r > 0 and g * r2[1] == r * r2[0]:
            return r1[1] * k
    return None
