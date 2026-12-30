"""ข้อ 10 — The multiples of 10.

``check`` lights every lamp; n is the number of lamps."""
PARAMS = {'n': 100}
ANSWER = 10
VARIANTS = [{'n': 75}]


def solve(n=100):
    return n // 10


def check(n=100):
    yellow, red = set(range(2, n + 1, 2)), set(range(5, n + 1, 5))
    return len(yellow & red)

