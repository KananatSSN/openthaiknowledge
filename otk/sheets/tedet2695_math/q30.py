"""ข้อ 30 — The last digit is 2 or 8, and the other two are different digits of 0, 1, 2, 5, 8.

``check`` mirrors the strokes of the digits; b is the limit."""
from itertools import permutations

PARAMS = {'b': 50}
ANSWER = 24
VARIANTS = [{'b': 60}]


# strokes: top, middle, bottom, upper left, upper right, lower left, lower right
DIGIT = ('1011111', '0000101', '1110110', '1110101', '0101101', '1111001', '1111011', '1001101', '1111111', '1111101')


def swap(s):
    """The mirror image; the narrow 1 stays a 1 on either side."""
    return s if s == DIGIT[1] else s[:3] + s[4] + s[3] + s[6] + s[5]


def solve(b=50):
    mirror = {'0': '0', '1': '1', '2': '5', '5': '2', '8': '8'}
    return sum(z != '0' and float(mirror[z] + mirror[y] + '.' + mirror[x]) > b for x, y, z in permutations(mirror, 3))


def check(b=50):
    count = 0
    for n in range(1000):
        t = f'{n:03d}'
        seen = [swap(DIGIT[int(c)]) for c in t[::-1]]
        if len(set(t)) == 3 and t[2] != '0' and all(s in DIGIT for s in seen):
            u, v, w = (DIGIT.index(s) for s in seen)
            count += 100 * u + 10 * v + w > 10 * b
    return count
