"""ข้อ 15 — 2 kg 5 ขีด − 1 kg 8 ขีด = 7 ขีด = 700 g (option 3).

Each weight is (kilograms, ขีด). The answer is the difference in grams. ``check`` counts down a ขีด at a time."""

PARAMS = {'guess': (2, 5), 'real': (1, 8)}
ANSWER = 700
VARIANTS = [{'real': (1, 2)}, {'guess': (3, 0)}, {'guess': (0, 9), 'real': (2, 1)}]


def solve(guess=(2, 5), real=(1, 8)):
    return abs((10 * guess[0] + guess[1]) - (10 * real[0] + real[1])) * 100


def check(guess=(2, 5), real=(1, 8)):
    a, b = sorted((10 * guess[0] + guess[1], 10 * real[0] + real[1]))
    g = 0
    while a < b:
        a += 1
        g += 100
    return g
