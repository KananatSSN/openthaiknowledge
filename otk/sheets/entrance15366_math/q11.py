"""ข้อ 11 — P(1) = 3 + a + b = 5 and P(−3) = −25 + 9a − 3b = 5 give a = 3, b = −1.

``check`` tries whole a and b in P."""
PARAMS = {'rest': 5}
ANSWER = 1
VARIANTS = [{'rest': 2}, {'rest': -1}]


def solve(rest=5):
    # a + b = rest − 3 and 9a − 3b = rest + 25
    a = (4 * rest + 16) / 12
    return a + 2 * (rest - 3 - a)


def check(rest=5):
    def P(x, a, b):
        return ((x + a) * x + b) * x + 2
    (a, b), = [(a, b) for a in range(-40, 41) for b in range(-40, 41) if P(1, a, b) == P(-3, a, b) == rest]
    return a + 2 * b
