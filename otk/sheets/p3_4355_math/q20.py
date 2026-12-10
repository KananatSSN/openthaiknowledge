"""ข้อ 20 — guessing 11 m for 10 m 25 cm is 75 cm out (option 4).

The guess is in metres and the measurement (metres, centimetres). The answer is the error in centimetres. ``check`` counts up from the smaller."""

PARAMS = {'guess': 11, 'real': (10, 25)}
ANSWER = 75
VARIANTS = [{'real': (10, 60)}, {'guess': 12}, {'guess': 5, 'real': (5, 40)}]


def solve(guess=11, real=(10, 25)):
    return abs(100 * guess - (100 * real[0] + real[1]))


def check(guess=11, real=(10, 25)):
    a, b = sorted((100 * guess, 100 * real[0] + real[1]))
    k = 0
    while a + k < b:
        k += 1
    return k
